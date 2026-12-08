> Read together with `RUNBOOK_core.md` (hard rules, setup, section S). Index of all sections: `RUNBOOK.md`.

## D. Upload task (Mon–Sat ~14:00 and ~18:00; Sunday ~14:00)
Done automatically by the GitHub Action `.github/workflows/upload.yml` (`tools/upload.py`, Zapier MCP) – no Claude run needed. This section describes what it does (and is the manual fallback).
- Sunday ~14:00: doc (order 1) + Shorts order 2–3. Sunday's Short order 4 goes online Monday ~14:00 together with Monday's slot-1 Short. Log lines use the file's date.

1. `git pull`. Upload every pending .json for today that is not yet in `log/uploads.md` (the 14:00 run normally finds slot 1, the 18:00 run slot 2 – or, on an extra doc day, the extra doc package order 2–5, section E). If there is none: report "nothing pending" via SendUserMessage only if it is a production day (production failed), else stop.
   - **18:00 run on an extra doc day:** if `log/extra_docs.md` has today's line with `PLANNED` and nothing is pending yet, the extra production is still working: `git pull` every 10 minutes for up to 60 minutes. When the package appears (line becomes `DONE`), upload the doc (order 2) first, then the 3 Shorts with its link (same rules as Sunday). If the line becomes `FAILED`, upload the slot-2 Short instead. If still nothing after 45 minutes, report that the extra doc production failed.
2. Process files sorted by order. For each (Zapier MCP; always `inspect_zapier_actions` first):
   - **YouTube** `youtube_upload_video` (selected_api `YouTubeV4CLIAPI`, action `upload_video`): title, description (replace `{DOC_LINK}` with the doc's `play_url` from this run), `video` = raw URL, `thumbnail` = raw URL of png if any, `privacy_status` "public", tags, `made_for_kids` "false", `default_language` "en", `default_audio_language` "en", `category_id` "27" (Education), `notify_subscribers` "true".
   - **Drive archive** `google_drive_upload_file` (selected_api `GoogleDriveCLIAPI`, action `file`): `file` = raw URL, `folder` = `1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf` (folder "Deep Record Videos"), `new_name` = drive_name **without** ".mp4" (Drive adds the extension).
   - If an upload fails: retry once; on second failure keep the files in pending and report.
3. Append `- <DATE> <type>: <title> → <play_url>` to `log/uploads.md`, `git rm` the uploaded files from `out/pending/`, commit + push.
4. Send the user a short German message (SendUserMessage): what went online + YouTube links + Drive folder link https://drive.google.com/drive/folders/1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf
   - After the Sunday upload and after an extra doc upload (section E), the German message must also remind the user to set the documentary as "Related video" ("Ähnliches Video") on each of the 3 Shorts in YouTube Studio (list the 3 Shorts links + the doc link). This cannot be done through Zapier.
