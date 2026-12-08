> Read together with `RUNBOOK_core.md` (hard rules, setup, section S). Index of all sections: `RUNBOOK.md`.

## C. Hand-off format (production → upload)
Copy files to `out/pending/` in the repo:
- `<DATE>_<order>_<slug>.mp4` (+ optional `<DATE>_<order>_<slug>.png` thumbnail, < 2 MB)
- `<DATE>_<order>_<slug>.json`:
```json
{"type": "short", "title": "... #shorts", "description": "...\n\nImages: ...\nSources: ...\n\n#Tag #Tag",
 "tags": ["...", "..."], "thumbnail": null, "drive_name": "<DATE> Short - <Topic>"}
```
Doc: `"type": "doc"`, `"thumbnail": "<file>.png"`, `"drive_name": "<DATE> Doku - <Title>"`. Titles ≤ 100 chars, Shorts titles end with `#shorts`.
Descriptions: Shorts follow section S (2–3 sentences); docs 2–4 sentences of what the video covers + (doc: chapter timestamps `0:00 Intro` etc. computed from beat durations in `<job>/audio/durations.json` with the same pad rule as mixaudio.py) + `Images:` line (photo/clip credits) + Sources line + `💬 <viewer question>? Tell us in the comments.` line + 3–6 hashtags. Shorts of the doc (Sunday and extra doc, section E): they must be about that same day's documentary. Description starts with these two lines:
`▶ WATCH THE FULL DOCUMENTARY: <doc title>` then `{DOC_LINK}` on its own line, and repeat `▶ Full documentary: {DOC_LINK}` after the summary text.
Upload order is strict: the doc (order 1) first, then replace every `{DOC_LINK}` with `https://www.youtube.com/watch?v=<doc video id>`. If the doc upload fails, do NOT upload its Shorts; keep them in pending and report.
Commit + push. Then verify each raw URL returns 200:
`curl -sI https://raw.githubusercontent.com/Xamxis/deep-record-upload/main/out/pending/<file> | head -1`
