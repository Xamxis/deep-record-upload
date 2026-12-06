#!/bin/bash
# YouTube-Dashboard auf dem Raspberry Pi installieren oder aktualisieren.
# Aufruf:  curl -fsSL https://raw.githubusercontent.com/Xamxis/deep-record-upload/main/dashboard/install.sh | bash
set -e
DIR="$HOME/yt-dashboard"
BASE="https://raw.githubusercontent.com/Xamxis/deep-record-upload/main/dashboard"
mkdir -p "$DIR"; cd "$DIR"
echo "== Lade Dashboard-Dateien =="
curl -fsSL "$BASE/server.py" -o server.py
curl -fsSL "$BASE/index.html" -o index.html

if [ ! -f config.json ]; then
  echo
  read -rp "YouTube-API-Schlüssel einfügen und Enter drücken: " KEY </dev/tty
  KEY="$(echo "$KEY" | tr -d '[:space:]')"
  TEST=$(curl -s "https://www.googleapis.com/youtube/v3/channels?part=id&id=UC0PDdhyMzxkdzR0CX1zO64g&key=$KEY")
  if ! echo "$TEST" | grep -q '"items"'; then
    echo "FEHLER: Der Schlüssel funktioniert nicht. Antwort von Google:"; echo "$TEST" | head -20; exit 1
  fi
  cat > config.json <<CFG
{
  "api_key": "$KEY",
  "port": 8090,
  "refresh_minutes": 5,
  "rotate_seconds": 30,
  "channels": [
    {"key": "deeprecord", "name": "Deep Record", "id": "UC0PDdhyMzxkdzR0CX1zO64g", "accent": "#F5B841"},
    {"key": "wth", "name": "Wait, That Happened?", "id": "UCCK1aprn_EqnQ6tDG8QdjNA", "accent": "#FF5FA2"}
  ]
}
CFG
  chmod 600 config.json
  echo "Schlüssel ok, config.json angelegt."
else
  echo "config.json existiert schon (wird behalten)."
fi

echo "== Richte Autostart ein =="
sudo tee /etc/systemd/system/yt-dashboard.service >/dev/null <<SVC
[Unit]
Description=YouTube Dashboard
After=network-online.target
Wants=network-online.target

[Service]
User=$USER
WorkingDirectory=$DIR
ExecStart=/usr/bin/python3 $DIR/server.py
Restart=always
RestartSec=15

[Install]
WantedBy=multi-user.target
SVC
sudo systemctl daemon-reload
sudo systemctl enable yt-dashboard >/dev/null 2>&1
sudo systemctl restart yt-dashboard
sleep 4
if systemctl is-active --quiet yt-dashboard; then
  IP=$(hostname -I | awk '{print $1}')
  echo
  echo "FERTIG! Das Dashboard läuft:  http://$IP:8090"
  echo "Diese Adresse brauchst du für das Surface."
else
  echo "Dienst läuft nicht. Fehler anzeigen mit:  journalctl -u yt-dashboard -n 30"
fi
