> Read together with `RUNBOOK_core.md` (hard rules, setup, section S). Index of all sections: `RUNBOOK.md`.

## E. Extra documentary for a really big topic (Mon–Sat check at ~12:00, max ONCE per week)
A separate run checks Mon–Sat at ~12:00 whether a REALLY big topic is dominating the world right now. If yes, it makes a short documentary (max 10 min) + 3 Shorts about it, which go online at ~18:00 **instead of** the normal slot-2 Short. The 14:00 Short of that day stays. The Sunday documentary always happens as usual and does not count toward the limit.
1. **Weekly limit:** `git pull`, read `log/extra_docs.md`. If there is already a line with status `PLANNED` or `DONE` dated in the current week (Monday–Sunday, Europe/Vienna), stop quietly. `FAILED` lines do not count.
2. **The check (be strict – most days the answer is NO):** research the last 24–48 h (8–12 searches: world news, "trending now", Google Trends / most searched, BBC, Reuters, AP, Al Jazeera, DW, Guardian, NYT front pages). Say YES only if ALL of these hold:
   - **dominating:** it is the lead or a top story at at least 3 major international outlets on different continents today;
   - **everyone talks about it:** clearly trending (top searches, huge discussion online), not just covered;
   - **long debated & world interest:** a topic that has been discussed for a long time (or will clearly be discussed for weeks/months) and matters to people in many countries;
   - **substance:** enough confirmed, sourced facts for a 5–10 minute documentary (two reputable sources per number, hard rule 3);
   - **new:** not already a DOC or EXTRA-DOC in `log/topics.md` (unless there is major new news), and allowed by the hard rules (war/tragedy only if really important, hard rule 2).
   Normal "interesting news" is NOT enough – that is what the daily Shorts are for. If in doubt: NO. If NO: stop quietly (no message, no commit).
3. **If YES – reserve the slot immediately** (so the 15:30 slot-2 run skips): append `- <DATE> PLANNED: <topic>` to `log/extra_docs.md`, commit + push right away.
4. Produce like section B, with these differences:
   - Job dir `/home/claude/jobs/<DATE>-extra/`. Research 12–20 searches/fetches.
   - Length **5 to 10 minutes, never over 10:00** (rough guide: 10 min ≈ 1,500 words / ~7 chapters / ~50 beats). Same doc structure rules as B3 (first 60 s = Short structure, no agenda/disclaimer/methodology at the start, chapters open with a question, search title). Cold open, intro ≤ 40 s, a new question/reveal every 60–90 s, last chapter "Fact Check"/sources. If `make_doc.sh` reports > 10:00, trim and rebuild.
   - Thumbnail as in B5. Three Shorts about this documentary exactly like B6 (same CTA card style, section S rules, real photos).
   - Hand-off (section C) with orders **2 (doc, with thumbnail), 3, 4, 5 (Shorts with `{DOC_LINK}`)** – order 1 is the 14:00 Short. Doc `"drive_name": "<DATE> Extra-Doku - <Title>"`.
   - Append `- <DATE> EXTRA-DOC: <topic> (<main numbers>)` to `log/topics.md`, change today's line in `log/extra_docs.md` to `- <DATE> DONE: <topic>`. Commit + push, check the raw URLs return 200. Do NOT upload: the 18:00 upload run publishes it.
5. **Deadline / fallback:** the hand-off must be pushed by ~17:40. If the production fails or will clearly not be ready by then, change today's line to `- <DATE> FAILED: <topic> (<reason>)`, remove any partial files from `out/pending/`, and make the normal slot-2 Short yourself (section A, order 2) so 18:00 still has a video. Report the failure in one short German sentence.
6. Finish (only on YES) with a short German message: which topic, why it qualified (the 3 outlets + trend evidence), doc length, the 3 Short titles, "geht um 18 Uhr online".
