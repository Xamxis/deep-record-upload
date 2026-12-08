> Read together with `RUNBOOK_core.md` (hard rules, setup, section S). Index of all sections: `RUNBOOK.md`.

## A. Daily news Shorts (Mon–Sat, two per day, production task)
Mon–Sat there are **two Shorts per day**: slot 1 goes online at ~14:00, slot 2 at ~18:00 (Europe/Vienna). Each slot has its own production run (slot 1 ~10:00, slot 2 ~15:30) and its own upload run.
- Slot 1 uses hand-off order `1`, slot 2 uses order `2` (file names `<DATE>_<order>_<slug>.*`, job dir `/home/claude/jobs/<DATE>-short<slot>/`).
- Slot 2 must pick a **different story** than slot 1: `git pull` first and read today's line(s) in `log/topics.md`; never repeat today's topic or a close variant.
- **Slot 2 skip rule (extra doc day, section E):** before anything else, `git pull` and read `log/extra_docs.md`. If it has a line for today with status `PLANNED` or `DONE`, do NOT make a slot-2 Short: stop quietly (no message). Only if there is no line for today, or today's line says `FAILED`, make slot 2 as usual.
1. Research: WebSearch for the most important world news of the last ~24 h (several searches: "news today", science, tech, economy, space, health…). Pick ONE story following the hard rules and the style rules in section S (twist/tension, actively searched today, easy to explain with 2–4 numbers).
2. Create `/home/claude/jobs/<DATE>-short/shorts_spec.py` modeled on `pipeline/example_shorts_spec.py`:
   - `SHORTS = [dict(slug="<DATE>_<topic>", tag="CURIOSITY QUESTION · MAX ~32 CHARS", beats=[...])]`
   - beat visuals: `big` (big, cap) · `facts` (h, items[≤3 short lines], warn=True for red accent) · `quote` (q, who, where) · `photo` (cap, img). **No `cta` beat in daily Shorts** (section S rule 5).
   - Exactly 4 content beats following the arc in section S (beat 1 = `big` number on a photo, beat 2 = re-hook without background, beat 4 = status with `warn=True` ending with the loop question), total narration ~60–85 words → 25–35 s.
   - `CTA_KICKER='DEEP RECORD'`, `CTA_TITLE='ONE STORY.\nEVERY DAY.'`, `CTA_SUB='A new story every day'` (must still be defined in the spec file, but the card is not used because there is no `cta` beat)
   - `GLYPHS` = 6–8 short numbers/words from the story (background decoration).
   - `TTS_FIX` for names/abbreviations the voice may mispronounce; `CAPFIX` = (spoken words, caption digits) pairs so captions show digits.
3. Photos and clips: pick and download them with `pipeline/images.py` into `<job>/img/` (section S, rule 8), then add `img=` / `vid=` to the beats.
   Render: `WORK=<job> python3 pipeline/music.py && WORK=<job> python3 pipeline/shorts.py`
   Output: `<job>/shorts/Deep_Record_<slug>.mp4`. Look at the `chk_0_*.png` frames (Read tool) – fix overflow/typos and re-render if needed. Run the self-check (section S rule 9).
4. Hand off to the upload task: see section C (type `short`, order = slot number).
5. Append to `log/topics.md`: `- <DATE> short<slot>: <one-line topic> (<main numbers>)`. Commit + push.
