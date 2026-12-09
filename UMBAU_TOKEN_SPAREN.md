# Umbau "Token sparen" – pausiert (Stand 2026-12-09)

Timon hat den Umbau am 2026-12-09 zurückgestellt ("wir machen später weiter").
Der komplette Umbau liegt auf dem Branch **`token-sparen`** (Commit a625791):

- `.github/workflows/upload.yml` + `tools/upload.py` + `tools/zapmcp.py`: Uploads ohne Claude über Zapier MCP
  (Mo–Sa 14:00 + 18:00, So 14:00; So Doku + Shorts 2–3, Short 4 Montag 14:00; wartet bis 60 Min;
  startet zusätzlich beim Produktions-Push und schläft bis zur Slot-Zeit, weil GitHub-Cron oft Stunden zu spät startet).
- `.github/workflows/stats.yml` + `tools/stats.py`: Statistik-Tabelle alle 2 Tage 0:00 (gleiche Zellen wie die Claude-Aufgabe).
- `RUNBOOK_core.md` + `runbook/A_short.md, B_doku.md, C_handoff.md, D_upload.md, E_grossthema.md`: Runbook aufgeteilt.

Getestet: mit einem lokalen Test-MCP-Server (Upload-Reihenfolge, {DOC_LINK}, Montags-Short, Doppel-Schutz, Statistik-Werte).
Noch NICHT getestet: echter Zapier-Server, weil das Secret fehlte.

Zum Weitermachen:
1. Auf mcp.zapier.com Server "GitHub Deep Record" anlegen (YouTube Upload Video, YouTube Make API GET Request,
   Google Drive Upload File, Google Drive Make API GET + Mutating Request; YouTube-Konto Deep Record Docu).
2. Adresse als Repository-Secret `ZAPIER_MCP_URL` eintragen (nie in Dateien/Logs/Chat).
3. Branch `token-sparen` nach main mergen, Probelauf: Actions → "Upload (Zapier)" → Run workflow (dry_run).
4. Claude-Aufgaben auf die kurzen Runbook-Dateien umstellen, Upload-Aufgaben erst nach 2 erfolgreichen Action-Uploads pausieren.
