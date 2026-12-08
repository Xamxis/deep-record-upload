#!/usr/bin/env python3
"""Update the Google Sheet "Deep Record Statistiken" without Claude (GitHub Actions → Zapier MCP).

Same logic and cells as the former scheduled task "Statistik-Update Tabelle (12 + 18 Uhr)":
sheets Kanal (A1:B17), Videos (A1:O…) and one appended row in Verlauf. Only values, never formats.
Runs every 2nd day at 0:00 Europe/Vienna (checked here; GitHub cron is UTC).

  python3 tools/stats.py               # scheduled: checks 0:00 Vienna + every-2nd-day
  python3 tools/stats.py --force       # run now
  python3 tools/stats.py --dry-run     # read everything, print, write nothing
"""
import argparse
import asyncio
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zapmcp import Zapier, ZapierError, scrub  # noqa: E402

VIE = ZoneInfo("Europe/Vienna")
SHEET = "1Rxbi3Hku4Bch6RipRV8Nn_UhK5LZXyZL3QMJt7Zb4oc"
SHEETS = f"https://sheets.googleapis.com/v4/spreadsheets/{SHEET}"
YT = "https://www.googleapis.com/youtube/v3/"
UPLOADS = "UU0PDdhyMzxkdzR0CX1zO64g"
HINT = ("Spalten mit * im Blatt Videos kommen aus YouTube Analytics (2–3 Tage verzögert, "
        "leer = noch keine Daten). Update alle 2 Tage um 0:00.")
STATUS_DE = {"public": "öffentlich", "unlisted": "nicht gelistet", "private": "privat"}
HEADER = ["Video-ID", "Titel", "Typ", "Veröffentlicht", "Länge", "Status", "Aufrufe", "Likes", "Kommentare",
          "Wiedergabezeit (Min)*", "Ø Wiedergabedauer (s)*", "Ø angesehen (%)*", "Geteilt*", "Abos gewonnen*", "Link"]


def is_run_day(d):
    """Every second day (by day number), so the rhythm never breaks at month/year ends."""
    return d.toordinal() % 2 == 1          # 2026-12-09 = run day


def scheduled_ok():
    sched = os.environ.get("SCHEDULE", "").strip()
    now = dt.datetime.now(dt.timezone.utc)
    if sched:   # the cron line that started us (UTC) – which DST variant is it?
        minute, hour = map(int, sched.split()[:2])
        t = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        if t - now > dt.timedelta(hours=12):
            t -= dt.timedelta(days=1)
        if t - now < dt.timedelta(hours=-12):
            t += dt.timedelta(days=1)
        v = t.astimezone(VIE)
    else:
        v = now.astimezone(VIE)
    if (v.hour, v.minute) != (0, 0) and sched:
        print(f"Cron '{sched}' = {v:%H:%M} Wien, nicht 0:00 (andere Sommer-/Winterzeit-Variante) → nichts zu tun.")
        return False
    if not is_run_day(v.date()):
        print(f"{v.date()} ist kein Statistik-Tag (alle 2 Tage) → nichts zu tun.")
        return False
    return True


def iso_seconds(d):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m:
        return 0
    dd, h, mi, s = (int(x or 0) for x in m.groups())
    return dd * 86400 + h * 3600 + mi * 60 + s


def vie_str(t):
    return t.astimezone(VIE).strftime("%d.%m.%Y %H:%M")


def num(x):
    try:
        f = float(x)
        return int(f) if f == int(f) else f
    except (TypeError, ValueError):
        return ""


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not (a.force or a.dry_run) and not scheduled_ok():
        return
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(VIE).date().isoformat()

    async with Zapier() as z:
        yt_get = z.find(r"youtube.*api_get")
        drv_get = z.find(r"google_drive.*api_get")
        drv_mut = z.find(r"google_drive.*mutating")
        print(f"tools/list: {len(z.tools)} Werkzeuge; verwendet: {yt_get}, {drv_get}, {drv_mut}")

        # 1. channel
        ch = (await z.api(yt_get, YT + "channels", querystring=dict(part="statistics", mine="true")))["items"][0]["statistics"]
        # 2. all video ids
        ids, token = [], None
        while True:
            q = dict(part="contentDetails", playlistId=UPLOADS, maxResults=50)
            if token:
                q["pageToken"] = token
            body = await z.api(yt_get, YT + "playlistItems", querystring=q)
            ids += [i["contentDetails"]["videoId"] for i in body.get("items", [])]
            token = body.get("nextPageToken")
            if not token:
                break
        # 3. video details
        vids = []
        for k in range(0, len(ids), 50):
            body = await z.api(yt_get, YT + "videos", querystring=dict(
                part="snippet,statistics,contentDetails,status", id=",".join(ids[k:k + 50]), maxResults=50))
            vids += body.get("items", [])
        # 4. analytics per video + channel totals
        rep = "https://youtubeanalytics.googleapis.com/v2/reports"
        base = dict(ids="channel==MINE", startDate="2024-06-01", endDate=today)
        per = await z.api(yt_get, rep, querystring=dict(base, dimensions="video", maxResults=200, sort="-views",
                          metrics="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained"))
        tot = await z.api(yt_get, rep, querystring=dict(base,
                          metrics="views,estimatedMinutesWatched,averageViewDuration,likes,comments,shares,subscribersGained,subscribersLost"))

        def rows_by_name(r):
            heads = [h["name"] for h in r.get("columnHeaders", [])]
            return [dict(zip(heads, row)) for row in r.get("rows", []) or []]

        an = {r["video"]: r for r in rows_by_name(per)}
        tt = (rows_by_name(tot) or [{}])[0]

        # 5. build values (all data is there – only now write)
        vids.sort(key=lambda v: v["snippet"]["publishedAt"], reverse=True)
        vrows, likes, comments = [], 0, 0
        for v in vids:
            st, sec = v.get("statistics", {}), iso_seconds(v["contentDetails"].get("duration"))
            pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
            r = an.get(v["id"])
            likes += int(st.get("likeCount", 0))
            comments += int(st.get("commentCount", 0))
            vrows.append([
                v["id"], v["snippet"]["title"], "Short" if sec <= 60 else "Doku", vie_str(pub),
                f"{sec // 60}:{sec % 60:02d}", STATUS_DE.get(v["status"]["privacyStatus"], v["status"]["privacyStatus"]),
                int(st.get("viewCount", 0)), int(st.get("likeCount", 0)), int(st.get("commentCount", 0)),
                num(r["estimatedMinutesWatched"]) if r else "", num(r["averageViewDuration"]) if r else "",
                round(float(r["averageViewPercentage"]), 1) if r else "", num(r["shares"]) if r else "",
                num(r["subscribersGained"]) if r else "", f"https://youtu.be/{v['id']}"])
        stamp = vie_str(now)
        kanal = [
            ["Kennzahl", "Wert"],
            ["Zuletzt aktualisiert", stamp],
            ["Kanal", "Deep Record Docu (@deeprecorddocu)"],
            ["Abonnenten", int(ch.get("subscriberCount", 0))],
            ["Aufrufe gesamt", int(ch.get("viewCount", 0))],
            ["Videos gesamt", len(ids)],
            ["Likes gesamt (Summe Videos)", likes],
            ["Kommentare gesamt (Summe Videos)", comments],
            ["", ""],
            ["Analytics (YouTube Studio, 2–3 Tage Verzögerung)", ""],
            ["Wiedergabezeit gesamt (Min)", num(tt.get("estimatedMinutesWatched"))],
            ["Ø Wiedergabedauer (s)", num(tt.get("averageViewDuration"))],
            ["Geteilt", num(tt.get("shares"))],
            ["Abos gewonnen", num(tt.get("subscribersGained"))],
            ["Abos verloren", num(tt.get("subscribersLost"))],
            ["", ""],
            ["Hinweis", HINT],
        ]
        verlauf = [stamp, kanal[3][1], kanal[4][1], len(ids), likes, comments]
        top = max(vrows, key=lambda r: r[6]) if vrows else None
        print(f"Abonnenten {kanal[3][1]}, Aufrufe {kanal[4][1]}, Videos {len(ids)}, Likes {likes}, Kommentare {comments}")
        if top:
            print(f"Top-Video: {top[1]} ({top[6]} Aufrufe)")
        if a.dry_run:
            print("[dry-run] Kanal:", json.dumps(kanal, ensure_ascii=False))
            print("[dry-run] Videos: Kopf + %d Zeilen, erste: %s" % (len(vrows), json.dumps(vrows[:1], ensure_ascii=False)))
            print("[dry-run] Verlauf-Zeile:", verlauf)
            return

        col = await z.api(drv_get, f"{SHEETS}/values/Verlauf!A:A")
        n = len(col.get("values", [])) + 1
        await z.api(drv_mut, f"{SHEETS}/values:batchClear", method="POST",
                    body={"ranges": ["Kanal!A1:B30", "Videos!A2:O1000"]})
        await z.api(drv_mut, f"{SHEETS}/values:batchUpdate", method="POST", body={
            "valueInputOption": "RAW",
            "data": [{"range": "Kanal!A1", "values": kanal}, {"range": "Videos!A1", "values": [HEADER] + vrows}]})
        await z.api(drv_mut, f"{SHEETS}/values:batchUpdate", method="POST", body={
            "valueInputOption": "USER_ENTERED", "data": [{"range": f"Verlauf!A{n}", "values": [verlauf]}]})
        print(f"Tabelle aktualisiert ({stamp}), Verlauf-Zeile {n}.")
        out = os.environ.get("GITHUB_STEP_SUMMARY")
        if out:
            with open(out, "a", encoding="utf-8") as fh:
                fh.write(f"- Statistik {stamp}: {kanal[3][1]} Abonnenten, {kanal[4][1]} Aufrufe, {len(ids)} Videos"
                         + (f", Top: {top[1]} ({top[6]})" if top else "") + "\n")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (SystemExit, KeyboardInterrupt):
        raise
    except BaseException as e:  # noqa: BLE001 – never let a traceback print the secret address
        print("FEHLER:", scrub(e if isinstance(e, ZapierError) else repr(e))[:3000], file=sys.stderr)
        sys.exit(1)
