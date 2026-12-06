#!/usr/bin/env python3
"""YouTube-Dashboard fuer den Raspberry Pi.

Holt alle paar Minuten die oeffentlichen Zahlen der Kanaele aus der YouTube Data API v3,
speichert einen Verlauf in SQLite und stellt eine Vollbild-Seite bereit, die zwischen
den Kanaelen wechselt. Nur Python-Standardbibliothek, keine Installation noetig.

Start:  python3 server.py            (liest config.json im selben Ordner)
"""
import json, os, sqlite3, threading, time, urllib.parse, urllib.request, datetime as dt, traceback
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, 'config.json'), encoding='utf-8'))
API_KEY = CFG['api_key']
PORT = int(CFG.get('port', 8090))
REFRESH_MIN = max(2, int(CFG.get('refresh_minutes', 5)))
DB_PATH = os.path.join(HERE, 'history.db')
API = 'https://www.googleapis.com/youtube/v3/'

STATE = {'updated': None, 'channels': {}, 'error': None}
LOCK = threading.Lock()


def api(endpoint, **params):
    params['key'] = API_KEY
    url = API + endpoint + '?' + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def db():
    con = sqlite3.connect(DB_PATH)
    con.execute('CREATE TABLE IF NOT EXISTS snap (ts INTEGER, channel TEXT, subs INTEGER, views INTEGER,'
                ' likes INTEGER, videos INTEGER)')
    con.execute('CREATE INDEX IF NOT EXISTS snap_ch_ts ON snap(channel, ts)')
    return con


def fetch_channel(ch):
    q = {'part': 'snippet,statistics,contentDetails'}
    if ch.get('id'):
        q['id'] = ch['id']
    else:
        q['forHandle'] = ch['handle'].lstrip('@')
    items = api('channels', **q).get('items', [])
    if not items:
        raise RuntimeError('Kanal nicht gefunden: ' + ch.get('handle', ch.get('id', '?')))
    c = items[0]
    uploads = c['contentDetails']['relatedPlaylists']['uploads']
    ids, token = [], None
    while True:
        p = {'part': 'contentDetails', 'playlistId': uploads, 'maxResults': 50}
        if token:
            p['pageToken'] = token
        r = api('playlistItems', **p)
        ids += [i['contentDetails']['videoId'] for i in r.get('items', [])]
        token = r.get('nextPageToken')
        if not token or len(ids) >= 2000:
            break
    vids = []
    for i in range(0, len(ids), 50):
        r = api('videos', part='snippet,statistics,contentDetails', id=','.join(ids[i:i + 50]))
        for v in r.get('items', []):
            s = v.get('statistics', {})
            vids.append({
                'id': v['id'],
                'title': v['snippet']['title'],
                'published': v['snippet']['publishedAt'],
                'views': int(s.get('viewCount', 0)),
                'likes': int(s.get('likeCount', 0)),
                'comments': int(s.get('commentCount', 0)),
                'thumb': f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg",
                'short': '#short' in v['snippet']['title'].lower() or _secs(v['contentDetails'].get('duration', '')) <= 180,
            })
    st = c['statistics']
    return {
        'key': ch['key'],
        'name': ch.get('name') or c['snippet']['title'],
        'handle': c['snippet'].get('customUrl', ch.get('handle', '')),
        'avatar': c['snippet']['thumbnails'].get('high', c['snippet']['thumbnails']['default'])['url'],
        'accent': ch.get('accent', '#F5B841'),
        'subs': int(st.get('subscriberCount', 0)),
        'views': int(st.get('viewCount', 0)),
        'videos': int(st.get('videoCount', len(vids))),
        'likes': sum(v['likes'] for v in vids),
        'comments': sum(v['comments'] for v in vids),
        'list': vids,
    }


def _secs(iso):
    # ISO-8601 Dauer wie PT1M3S -> Sekunden
    n, tot = '', 0
    for ch in iso.replace('PT', '').replace('P', ''):
        if ch.isdigit():
            n += ch
        else:
            tot += int(n or 0) * {'H': 3600, 'M': 60, 'S': 1}.get(ch, 0); n = ''
    return tot


def enrich(c, con):
    """Zuwachs heute + 30-Tage-Verlauf aus dem gespeicherten Verlauf."""
    now = dt.datetime.now()
    midnight = int(dt.datetime(now.year, now.month, now.day).timestamp())
    row = con.execute('SELECT subs, views, likes, ts FROM snap WHERE channel=? AND ts<? ORDER BY ts DESC LIMIT 1',
                      (c['key'], midnight)).fetchone()
    since_start = False
    if not row:
        row = con.execute('SELECT subs, views, likes, ts FROM snap WHERE channel=? ORDER BY ts ASC LIMIT 1',
                          (c['key'],)).fetchone()
        since_start = True
    if row:
        c['today'] = {'subs': c['subs'] - row[0], 'views': c['views'] - row[1], 'likes': c['likes'] - row[2],
                      'since_start': since_start}
    else:
        c['today'] = {'subs': 0, 'views': 0, 'likes': 0, 'since_start': True}
    start = int((now - dt.timedelta(days=31)).timestamp())
    days = {}
    for ts, subs, views, likes in con.execute(
            'SELECT ts, subs, views, likes FROM snap WHERE channel=? AND ts>=? ORDER BY ts', (c['key'], start)):
        d = dt.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
        days[d] = {'date': d, 'subs': subs, 'views': views, 'likes': likes}  # letzter Wert des Tages
    c['history'] = list(days.values())[-31:]
    first = con.execute('SELECT MIN(ts) FROM snap WHERE channel=?', (c['key'],)).fetchone()[0]
    c['history_since'] = dt.datetime.fromtimestamp(first).strftime('%d.%m.%Y') if first else None
    vids = c.pop('list')
    c['top'] = sorted(vids, key=lambda v: -v['views'])[:5]
    c['best'] = c['top'][0] if c['top'] else None
    c['latest'] = max(vids, key=lambda v: v['published']) if vids else None
    return c


def refresh_loop():
    while True:
        try:
            con = db()
            out = {}
            for ch in CFG['channels']:
                try:
                    c = fetch_channel(ch)
                    con.execute('INSERT INTO snap VALUES (?,?,?,?,?,?)',
                                (int(time.time()), c['key'], c['subs'], c['views'], c['likes'], c['videos']))
                    con.commit()
                    out[ch['key']] = enrich(c, con)
                except Exception as e:  # ein Kanal-Fehler soll den anderen nicht stoppen
                    traceback.print_exc()
                    with LOCK:
                        old = STATE['channels'].get(ch['key'])
                    out[ch['key']] = dict(old or {'key': ch['key'], 'name': ch.get('name', ch['key'])},
                                          error=str(e))
            con.close()
            with LOCK:
                STATE['channels'] = out
                STATE['updated'] = dt.datetime.now().isoformat(timespec='seconds')
                STATE['error'] = None
            print(time.strftime('%H:%M:%S'), 'aktualisiert:',
                  ', '.join(f"{k}: {v.get('subs')} Abos / {v.get('views')} Aufrufe" for k, v in out.items()), flush=True)
        except Exception as e:
            traceback.print_exc()
            with LOCK:
                STATE['error'] = str(e)
        time.sleep(REFRESH_MIN * 60)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith('/api/data'):
            with LOCK:
                data = {'updated': STATE['updated'], 'error': STATE['error'],
                        'rotate_seconds': int(CFG.get('rotate_seconds', 30)),
                        'refresh_minutes': REFRESH_MIN,
                        'channels': [STATE['channels'][c['key']] for c in CFG['channels'] if c['key'] in STATE['channels']]}
            self._send(200, json.dumps(data).encode(), 'application/json; charset=utf-8')
        elif self.path in ('/', '/index.html'):
            self._send(200, open(os.path.join(HERE, 'index.html'), 'rb').read(), 'text/html; charset=utf-8')
        else:
            self._send(404, b'not found', 'text/plain')


if __name__ == '__main__':
    threading.Thread(target=refresh_loop, daemon=True).start()
    print(f'Dashboard laeuft auf Port {PORT} (Aktualisierung alle {REFRESH_MIN} Min.)', flush=True)
    ThreadingHTTPServer(('0.0.0.0', PORT), Handler).serve_forever()
