#!/usr/bin/env python3
"""Deep Record upload (RUNBOOK section D) without Claude: GitHub Actions → Zapier MCP.

Slots (Europe/Vienna): Mon–Sat "midday" 14:00 (order 1) and "evening" 18:00 (rest of today,
extra-doc package 2–5), Sunday "midday" 14:00 (doc first, then its Shorts with {DOC_LINK}).

  python3 tools/upload.py                       # scheduled: slot from $SCHEDULE (cron, UTC)
  python3 tools/upload.py --slot evening        # manual
  python3 tools/upload.py --dry-run             # only tools/list + planned steps, no upload/commit
"""
import argparse
import asyncio
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zapmcp import Zapier, ZapierError, scrub  # noqa: E402

VIE = ZoneInfo("Europe/Vienna")
ROOT = Path(__file__).resolve().parent.parent
PENDING = ROOT / "out" / "pending"
LOG = ROOT / "log" / "uploads.md"
EXTRA = ROOT / "log" / "extra_docs.md"
RAW = "https://raw.githubusercontent.com/Xamxis/deep-record-upload/main/out/pending/"
DRIVE_FOLDER = "1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf"
DRIVE_LINK = "https://drive.google.com/drive/folders/" + DRIVE_FOLDER
UPLOADS_PLAYLIST = "UU0PDdhyMzxkdzR0CX1zO64g"   # uploads of "Deep Record Docu"
SLOT_TIMES = {(13, 53): "midday", (17, 53): "evening"}
WAIT_STEP_MIN, WAIT_MAX_MIN = 10, 60

T_UPLOAD = r"youtube.*upload.*video"
T_DRIVE = r"google_drive.*upload_file"
T_YT_GET = r"youtube.*api_get"
T_DRIVE_GET = r"google_drive.*api_get"

summary_lines = []


def say(msg=""):
    print(scrub(msg), flush=True)


def summary(msg):
    summary_lines.append(msg)
    say(msg)


# ---------------------------------------------------------------- time / slot
def slot_from_schedule(sched, now_utc):
    """Map the cron line that started this run (UTC) to a Vienna slot; None = other DST variant."""
    minute, hour = sched.split()[:2]
    t = now_utc.replace(hour=int(hour), minute=int(minute), second=0, microsecond=0)
    if t - now_utc > dt.timedelta(hours=12):      # run started after UTC midnight (very late) – unlikely
        t -= dt.timedelta(days=1)
    v = t.astimezone(VIE)
    return SLOT_TIMES.get((v.hour, v.minute))


def decide_slot(args):
    now = dt.datetime.now(dt.timezone.utc)
    if args.slot != "auto":
        return args.slot
    if os.environ.get("EVENT") == "push":
        return None          # decided after git state is known (see slot_for_push)
    sched = os.environ.get("SCHEDULE", "").strip()
    if sched:
        s = slot_from_schedule(sched, now)
        if s is None:
            say(f"Cron '{sched}' ist heute nicht 13:53/17:53 Wiener Zeit (andere Sommer-/Winterzeit-Variante) → nichts zu tun.")
            sys.exit(0)
        return s
    return "midday" if now.astimezone(VIE).hour < 16 else "evening"


def slot_for_push(date):
    """Started by a production push to out/pending: pick the slot the new files belong to and
    sleep until its time (13:53 / 17:53 Vienna), so the upload is on time even when GitHub's cron is late."""
    now = dt.datetime.now(VIE)
    wd = now.weekday()
    for slot, (h, m) in (("midday", (13, 53)), ("evening", (17, 53))):
        if slot == "evening" and wd == 6:
            continue
        if slot == "midday" and now.hour >= 18:
            continue
        state = plan(slot, date)[0]
        if state == "ready":
            start = now.replace(hour=h, minute=m, second=0, microsecond=0)
            secs = (start - now).total_seconds()
            if secs > 0:
                say(f"Push erkannt: Slot {slot}, warte bis {start:%H:%M} Wien ({secs / 60:.0f} Min) …")
                time.sleep(secs)
            return slot
    say("Push erkannt, aber nichts für einen Upload-Slot bereit → nichts zu tun.")
    sys.exit(0)


# ---------------------------------------------------------------- repo state
def git(*a, check=True):
    return subprocess.run(["git", *a], cwd=ROOT, check=check, capture_output=True, text=True)


def pull():
    r = git("pull", "--rebase", "-q", check=False)
    if r.returncode:
        say("git pull fehlgeschlagen: " + r.stderr.strip())


def log_entries(date=None):
    """[(date, type, title, url)] of log/uploads.md (only lines of `date` if given)."""
    out = []
    for line in LOG.read_text(encoding="utf-8").splitlines():
        m = re.match(r"- (\d{4}-\d\d-\d\d) (\w[\w-]*): (.*) → (\S+)\s*$", line)
        if m and (date is None or m.group(1) == date):
            out.append((m.group(1), m.group(2), m.group(3).strip(), m.group(4)))
    return out


def extra_status(date):
    if not EXTRA.exists():
        return None
    st = None
    for line in EXTRA.read_text(encoding="utf-8").splitlines():
        m = re.match(rf"- {date} (PLANNED|DONE|FAILED)\b", line)
        if m:
            st = m.group(1)
    return st


def pending(date):
    items = []
    for j in sorted(PENDING.glob(f"{date}_*_*.json")):
        m = re.match(rf"{date}_(\d+)_", j.name)
        if not m:
            continue
        meta = json.loads(j.read_text(encoding="utf-8"))
        mp4 = j.with_suffix(".mp4")
        thumb = meta.get("thumbnail")
        items.append(dict(date=date, order=int(m.group(1)), json=j, mp4=mp4, meta=meta,
                          type=meta.get("type", "short"), title=meta["title"].strip(),
                          thumb=(PENDING / thumb) if thumb else None))
    items.sort(key=lambda f: (f["type"] != "doc", f["order"]))   # doc always first
    return items


def plan(slot, date):
    """→ (state 'ready'|'done'|'wait', files to upload, files already logged, reason)

    Sunday 14:00: doc (order 1) + the first two doc Shorts (orders 2, 3).
    Monday 14:00: the third doc Short (Sunday's order 4) IN ADDITION to the normal slot-1 Short.
    Mon–Sat 18:00: slot-2 Short, or the extra-doc package (orders 2–5).
    """
    d = dt.date.fromisoformat(date)
    wd = d.weekday()   # 0 = Mon … 6 = Sun
    logged_all = {t for _, _, t, _ in log_entries()}
    logged = log_entries(date)
    doc_logged = any(ty == "doc" for _, ty, _, _ in logged)
    pend = pending(date)
    carry = []
    if wd == 0 and slot == "midday":   # Sunday's 3rd doc Short goes online Monday 14:00
        carry = [f for f in pending((d - dt.timedelta(days=1)).isoformat()) if f["order"] >= 4]
    new = [f for f in pend if f["title"] not in logged_all]
    already = [f for f in pend + carry if f["title"] in logged_all]   # uploaded before, files still here
    carry = [f for f in carry if f["title"] not in logged_all]
    has_doc = any(f["type"] == "doc" for f in new) or doc_logged

    if slot == "midday" and wd == 6:          # Sunday: doc + 2 Shorts, Short 3 waits for Monday
        files = [f for f in new if f["order"] <= 3]
        if files and has_doc:
            return "ready", files, already, "Sonntag: Doku + 2 Doku-Shorts (3. Short folgt Montag 14:00)"
        if not files and doc_logged:
            return "done", [], already, "Sonntags-Doku ist schon im Log"
        return "wait", [], already, "Sonntags-Doku noch nicht in out/pending"
    if slot == "midday":
        files = [f for f in new if f["order"] == 1]
        if files:
            return "ready", files + carry, already, "Short Slot 1" + (" + 3. Doku-Short vom Sonntag" if carry else "")
        if logged:
            return "done" if not carry else "ready", carry, already, "heutiger Slot-1-Short ist schon im Log"
        return "wait", carry, already, "Short Slot 1 noch nicht in out/pending"
    # evening (Mon–Sat)
    if wd == 6:
        return "done", [], already, "Sonntag hat keinen 18-Uhr-Upload"
    ex = extra_status(date)
    if ex in ("PLANNED", "DONE"):
        if new and has_doc:
            return "ready", new, already, "Extra-Doku-Paket (Reihenfolge 2–5)"
        if not new and doc_logged:
            return "done", [], already, "Extra-Doku ist schon im Log"
        return "wait", [], already, f"Extra-Doku ist {ex}, Paket noch nicht da"
    if any(f["order"] >= 2 for f in new):
        return "ready", new, already, "Short Slot 2"
    if len(logged) >= 2:
        return "done", [], already, "heutiger 18-Uhr-Upload ist schon im Log"
    return "wait", [], already, "Short Slot 2 noch nicht in out/pending"


# ---------------------------------------------------------------- zapier steps
def find_id(obj):
    s = json.dumps(obj, ensure_ascii=False)
    for pat in (r"watch\?v=([\w-]{11})", r"youtu\.be/([\w-]{11})", r'"id"\s*:\s*"([\w-]{11})"'):
        m = re.search(pat, s)
        if m:
            return m.group(1)
    return None


async def recent_uploads(z):
    """{title: video_id} of the channel's ~25 newest uploads (to never upload twice)."""
    body = await z.api(z.find(T_YT_GET), "https://www.googleapis.com/youtube/v3/playlistItems",
                       querystring=dict(part="snippet", playlistId=UPLOADS_PLAYLIST, maxResults=25))
    return {it["snippet"]["title"].strip(): it["snippet"]["resourceId"]["videoId"] for it in body.get("items", [])}


async def youtube_upload(z, f, description, dry):
    meta = f["meta"]
    args = dict(title=f["title"], description=description, video=RAW + f["mp4"].name,
                thumbnail=(RAW + f["thumb"].name) if f["thumb"] else None,
                privacy_status="public", tags=meta.get("tags") or [], made_for_kids=False,
                default_language="en", default_audio_language="en", category_id="27",
                notify_subscribers=True)
    name = z.find(T_UPLOAD)
    if dry:
        shown = dict(z.fit_args(name, args))
        shown["description"] = shown.get("description", "")[:120].replace("\n", " ⏎ ") + " …"
        say(f"   [dry-run] {name}({json.dumps(shown, ensure_ascii=False)})")
        return "DRYRUNID000"
    for attempt in (1, 2):
        try:
            res = await z.call(name, args)
            vid = find_id(res)
            if not vid:
                raise ZapierError("keine Video-ID in der Antwort: " + scrub(json.dumps(res))[:600])
            return vid
        except ZapierError as e:
            say(f"   YouTube-Upload Versuch {attempt} fehlgeschlagen: {e}")
            await asyncio.sleep(20)
            try:   # maybe it went through anyway – never upload twice
                vid = (await recent_uploads(z)).get(f["title"])
                if vid:
                    say("   … ist trotzdem auf YouTube angekommen: " + vid)
                    return vid
            except ZapierError as e2:
                say("   Prüfung auf dem Kanal fehlgeschlagen: " + str(e2))
                return None   # can't verify → do not retry blindly
    return None


async def check_video(z, vid):
    """Verify privacy=public and no leftover {DOC_LINK}; returns a short German status text."""
    try:
        body = await z.api(z.find(T_YT_GET), "https://www.googleapis.com/youtube/v3/videos",
                           querystring=dict(part="status,snippet", id=vid))
        it = (body.get("items") or [{}])[0]
        priv = it.get("status", {}).get("privacyStatus", "?")
        desc = it.get("snippet", {}).get("description", "")
        ok = priv == "public" and "{DOC_LINK}" not in desc
        return ("✅" if ok else "⚠️") + f" Status {priv}" + ("" if "{DOC_LINK}" not in desc else ", {DOC_LINK} nicht ersetzt!")
    except ZapierError as e:
        return "⚠️ Prüfung fehlgeschlagen: " + str(e)[:200]


async def drive_has(z, name):
    q = f"name contains '{name.replace(chr(39), chr(92) + chr(39))}' and '{DRIVE_FOLDER}' in parents and trashed = false"
    body = await z.api(z.find(T_DRIVE_GET), "https://www.googleapis.com/drive/v3/files",
                       querystring=dict(q=q, fields="files(id,name)", pageSize=10))
    return bool(body.get("files"))


async def drive_archive(z, f, dry):
    name = f["meta"].get("drive_name") or f["mp4"].stem
    name = re.sub(r"\.mp4$", "", name)
    args = dict(file=RAW + f["mp4"].name, folder=DRIVE_FOLDER, new_name=name)
    tool = z.find(T_DRIVE)
    if dry:
        say(f"   [dry-run] {tool}({json.dumps(z.fit_args(tool, args), ensure_ascii=False)})")
        return True
    for attempt in (1, 2):
        try:
            await z.call(tool, args)
            return True
        except ZapierError as e:
            say(f"   Drive-Archiv Versuch {attempt} fehlgeschlagen: {e}")
            await asyncio.sleep(15)
            try:
                if await drive_has(z, name):
                    return True
            except ZapierError:
                pass
    return False


# ---------------------------------------------------------------- main
def commit_and_push(date, removed, titles):
    if not removed and not titles:
        return
    for p in removed:
        git("rm", "-q", "--ignore-unmatch", str(p.relative_to(ROOT)))
    git("add", "log/uploads.md")
    msg = f"Upload {date}: " + "; ".join(titles)[:150] if titles else f"Upload {date}: aufräumen"
    git("-c", "user.name=Deep Record Bot", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m", msg)
    for attempt in range(4):
        r = git("push", "-q", check=False)
        if r.returncode == 0:
            return
        say("push abgelehnt, hole Änderungen und versuche erneut …")
        git("pull", "--rebase", "-q", check=False)
        time.sleep(5)
    raise SystemExit("FEHLER: git push klappt nicht – Log/Pending bitte prüfen.")


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", choices=["auto", "midday", "evening"], default="auto")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-wait", action="store_true")
    ap.add_argument("--date", help="YYYY-MM-DD (default: heute in Wien)")
    args = ap.parse_args()
    dry = args.dry_run
    slot = decide_slot(args)
    date = args.date or dt.datetime.now(VIE).date().isoformat()
    if slot is None:
        slot = slot_for_push(date)
    say(f"Deep Record Upload – {date}, Slot {'14:00' if slot == 'midday' else '18:00'} (Wien)" + (" – DRY RUN" if dry else ""))

    async with Zapier() as z:
        say(f"tools/list: {len(z.tools)} Werkzeuge")
        for n in sorted(z.tools):
            say(f"  - {n}({', '.join(sorted(z.params(n)))})")
        for p in (T_UPLOAD, T_DRIVE, T_YT_GET, T_DRIVE_GET):
            say(f"  verwendet für /{p}/: {z.find(p)}")
        if dry:
            ch = await z.api(z.find(T_YT_GET), "https://www.googleapis.com/youtube/v3/channels",
                             querystring=dict(part="snippet", mine="true"))
            say("  YouTube-Kanal der Verbindung: " + ", ".join(i["snippet"]["title"] for i in ch.get("items", [])))

        # wait for production (every 10 min, max 60 min)
        waited = 0
        while True:
            if not dry:
                pull()
            state, files, already, why = plan(slot, date)
            say(f"Stand: {state} – {why}")
            if state != "wait" or dry or args.no_wait or waited >= WAIT_MAX_MIN:
                break
            say(f"… warte {WAIT_STEP_MIN} Min (bisher {waited} Min)")
            await asyncio.sleep(WAIT_STEP_MIN * 60)
            waited += WAIT_STEP_MIN

        removed, titles, failed = [], [], False
        # files already in the log but still pending: make sure they are archived, then remove
        for f in already:
            say(f"• schon hochgeladen laut Log: {f['title']} → Drive prüfen und aufräumen")
            if dry:
                continue
            name = re.sub(r"\.mp4$", "", f["meta"].get("drive_name") or f["mp4"].stem)
            try:
                ok = await drive_has(z, name) or await drive_archive(z, f, dry)
            except ZapierError as e:
                say("   Drive-Prüfung fehlgeschlagen: " + str(e))
                ok = False
            if ok:
                removed += [p for p in (f["json"], f["mp4"], f["thumb"]) if p]
            else:
                failed = True

        if state == "wait":
            if files:
                say("Lade trotzdem hoch, was schon bereit ist (3. Doku-Short vom Sonntag).")
            if dry:
                say("[dry-run] Es liegt noch nichts für diesen Slot bereit.")
            else:
                summary(f"❌ {date} {slot}: nach {waited} Min Warten liegt nichts bereit ({why}). Produktion fehlgeschlagen?")
                failed = True
        elif state == "done":
            say("Nichts zu tun.")

        doc_links = {d: u for d, ty, _, u in log_entries() if ty == "doc"}   # per file date
        online = await recent_uploads(z) if files else {}
        doc_failed = False
        for f in files:
            say(f"• {f['json'].name} ({f['type']}, Reihenfolge {f['order']}): {f['title']}")
            if not f["mp4"].exists():
                summary(f"❌ Datei fehlt: {f['mp4'].name}")
                failed = True
                doc_failed |= f["type"] == "doc"
                continue
            desc = f["meta"].get("description", "")
            doc_link = doc_links.get(f["date"])
            if "{DOC_LINK}" in desc:
                if doc_failed or not doc_link:
                    summary(f"❌ {f['title']}: Doku nicht online → Short bleibt in out/pending")
                    failed = True
                    continue
                desc = desc.replace("{DOC_LINK}", doc_link)
            if f["title"] in online:              # on the channel but not in the log → never twice
                vid = online[f["title"]]
                say("   ist schon auf dem Kanal: " + vid)
            else:
                vid = await youtube_upload(z, f, desc, dry)
            if not vid:
                summary(f"❌ YouTube-Upload fehlgeschlagen: {f['title']} (bleibt in out/pending)")
                failed = True
                if f["type"] == "doc":
                    doc_failed = True
                    summary("❌ Doku gescheitert → Shorts dieser Doku werden NICHT hochgeladen.")
                    break
                continue
            url = f"https://www.youtube.com/watch?v={vid}"
            if f["type"] == "doc":
                doc_links[f["date"]] = url
            if dry:
                await drive_archive(z, f, dry)
                continue
            with LOG.open("a", encoding="utf-8") as fh:
                fh.write(f"- {f['date']} {f['type']}: {f['title']} → {url}\n")   # date of the file (doc + its Shorts together)
            titles.append(f["title"])
            archived = await drive_archive(z, f, dry)
            check = await check_video(z, vid)
            summary(f"✅ {f['type']}: [{f['title']}]({url}) – {check}" + ("" if archived else " – ❌ Drive-Archiv fehlt"))
            if archived:
                removed += [p for p in (f["json"], f["mp4"], f["thumb"]) if p]
            else:
                failed = True

        if not dry:
            commit_and_push(date, removed, titles)
            if titles:
                summary(f"Drive-Ordner: {DRIVE_LINK}")
            if titles and any(f["type"] == "doc" or "{DOC_LINK}" in f["meta"].get("description", "") for f in files):
                summary("👉 Bitte in YouTube Studio bei den Shorts dieser Doku die Doku als „Ähnliches Video“ einstellen.")
        out = os.environ.get("GITHUB_STEP_SUMMARY")
        if out and summary_lines:
            with open(out, "a", encoding="utf-8") as fh:
                fh.write("\n".join(f"- {l}" for l in summary_lines) + "\n")
        if failed:
            sys.exit(1)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (SystemExit, KeyboardInterrupt):
        raise
    except BaseException as e:  # noqa: BLE001 – never let a traceback print the secret address
        print("FEHLER:", scrub(e if isinstance(e, ZapierError) else repr(e))[:3000], file=sys.stderr)
        sys.exit(1)
