# Deep Record – Runbook (index)

All times Europe/Vienna. Every Claude run reads **`RUNBOOK_core.md`** (hard rules, growth rules, setup, Short style section S) plus **only the file of its task**:

| Section | File | Who |
|---|---|---|
| A. Daily news Shorts (Mon–Sat, slot 1 ~10:00 → online 14:00, slot 2 ~15:30 → online 18:00) | `runbook/A_short.md` | Claude production runs |
| B. Sunday documentary + 3 Shorts (~8:00, hand-off by 13:45 → online 14:00; Short 4 Monday 14:00) | `runbook/B_doku.md` | Claude Sunday run |
| C. Hand-off format (production → upload) | `runbook/C_handoff.md` | every production run (A, B, E) |
| D. Upload (Mon–Sat 14:00 + 18:00, Sunday 14:00) | `runbook/D_upload.md` | GitHub Action `upload.yml` (no Claude) |
| E. Extra documentary for a really big topic (check Mon–Sat ~12:00, online 18:00) | `runbook/E_grossthema.md` | Claude check run |
| Statistics sheet "Deep Record Statistiken" (every 2nd day 0:00) | `tools/stats.py` | GitHub Action `stats.yml` (no Claude) |

GitHub Actions need the repository secret `ZAPIER_MCP_URL` (Zapier MCP server "GitHub Deep Record"). Never write that address into files, logs or commits.
