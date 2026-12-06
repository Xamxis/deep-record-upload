@echo off
REM ==== Hier die Adresse des Raspberry Pi eintragen (zeigt das Installationsskript am Ende an) ====
set PI=192.168.0.100

REM Bildschirm und Standby nie ausschalten, solange das Netzteil steckt
powercfg /change monitor-timeout-ac 0
powercfg /change standby-timeout-ac 0

REM kurz warten, bis WLAN verbunden ist
timeout /t 20 /nobreak >nul

REM Edge im Vollbild-Kiosk starten (beenden mit Alt+F4)
start "" msedge --kiosk "http://%PI%:8090" --edge-kiosk-type=fullscreen --no-first-run
