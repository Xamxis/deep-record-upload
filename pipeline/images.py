"""Licensed photos for Shorts/docs from Wikimedia Commons and NASA (no API key needed).

  python3 pipeline/images.py search "Tiangong space station" [commons|nasa]
      -> lists candidates: id, size, license, author (only licenses that are safe to reuse)
  python3 pipeline/images.py get "<id from search>" <job>/img/<name>.jpg
      -> downloads (~1600 px), writes <name>.json with credit + license, prints the credit line
  python3 pipeline/images.py credits <job>/img
      -> the "Images: ..." line for the video description (mandatory for CC BY / CC BY-SA)

Allowed licenses: public domain, CC0, CC BY, CC BY-SA (all allow commercial reuse with credit).
Never allowed: NC (non-commercial), ND (no derivatives), "fair use", unknown licenses.
NASA images are public domain unless the page says otherwise (we skip items with a
non-NASA 'photographer'/'secondary_creator' credit, because those can be third-party).
"""
import sys, os, re, json, html, urllib.parse, urllib.request

UA = 'DeepRecordBot/1.0 (educational video pipeline)'
OK = re.compile(r'^(public domain|pd|cc0|cc[- ]by(-sa)?( \d\.\d)?(\s.*)?)$', re.I)
BAD = re.compile(r'\b(nc|nd|non-?commercial|no ?deriv|fair use)\b', re.I)


def _get(url, tries=5):
    """curl (HTTP/2) instead of urllib: Wikimedia throttles Python's HTTP/1.1 client hard."""
    import subprocess, time
    for i in range(tries):
        r = subprocess.run(['curl', '-sS', '-L', '-m', '90', '-A', UA, '-w', '\n%{http_code}', url], capture_output=True)
        body, _, code = r.stdout.rpartition(b'\n')
        if r.returncode == 0 and code == b'200':
            return body
        if i == tries - 1 or code not in (b'429', b'503', b'000'):
            raise RuntimeError(f'download failed ({code.decode() or r.stderr.decode()[:200]}): {url}')
        print('rate limited, waiting', file=sys.stderr)
        time.sleep(min(60, 5 * 2 ** i))


def _clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()
    return re.sub(r'\s+', ' ', s)[:80]


def license_ok(lic):
    lic = (lic or '').strip()
    return bool(lic) and not BAD.search(lic) and bool(OK.match(lic))


def search_commons(q, n=12):
    u = ('https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6'
         f'&gsrlimit={n * 2}&gsrsearch={urllib.parse.quote(q + " filetype:bitmap")}'
         '&prop=imageinfo&iiprop=url|extmetadata|size|mime&iiurlwidth=1920&format=json')
    d = json.loads(_get(u))
    out = []
    for p in sorted(d.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 0)):
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        lic = m.get('LicenseShortName', {}).get('value', '')
        if not license_ok(lic) or ii.get('mime') not in ('image/jpeg', 'image/png') or ii['width'] < 900:
            continue
        out.append(dict(id='commons:' + p['title'], url=ii.get('thumburl') or ii['url'], w=ii['width'], h=ii['height'],
                        license=_clean(lic), author=_clean(m.get('Artist', {}).get('value', '')) or 'unknown',
                        page=ii.get('descriptionurl', ''), source='Wikimedia Commons'))
    _remember(out[:n])
    return out[:n]


CACHE = os.path.expanduser('~/.cache/deep-record-images.json')
def _remember(hits):
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    try: c = json.load(open(CACHE))
    except Exception: c = {}
    c.update({h['id']: h for h in hits})
    json.dump(c, open(CACHE, 'w'))


def search_nasa(q, n=12):
    d = json.loads(_get('https://images-api.nasa.gov/search?media_type=image&q=' + urllib.parse.quote(q)))
    out = []
    for it in d['collection']['items'][:n * 2]:
        m = it['data'][0]
        if m.get('photographer') or m.get('secondary_creator'):
            # third-party credit -> may not be public domain, skip to be safe
            if 'NASA' not in (m.get('photographer', '') + m.get('secondary_creator', '')):
                continue
        nid = m['nasa_id']
        out.append(dict(id='nasa:' + nid, url=None, w=0, h=0, license='Public domain', author=m.get('center', 'NASA') or 'NASA',
                        page=f'https://images.nasa.gov/details/{nid}', source='NASA', title=m.get('title', '')[:60]))
    return out[:n]


def search(q, src='commons'):
    return search_nasa(q) if src == 'nasa' else search_commons(q)


def get(iid, dest):
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    if iid.startswith('nasa:'):
        nid = iid[5:]
        files = json.loads(_get('https://images-api.nasa.gov/asset/' + urllib.parse.quote(nid)))['collection']['items']
        hrefs = [f['href'] for f in files if f['href'].lower().endswith('.jpg')]
        pick = next((h for h in hrefs if '~orig' in h), None) or next((h for h in hrefs if '~large' in h), hrefs[0])
        meta = dict(id=iid, license='Public domain', author='NASA', source='NASA', page=f'https://images.nasa.gov/details/{nid}')
        url = pick.replace('http://', 'https://')
    else:
        title = iid.split(':', 1)[1]
        try: hits = [json.load(open(CACHE))[iid]]
        except Exception: hits = []
        if not hits:  # direct lookup by title (one API call)
            u = ('https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|extmetadata|size|mime'
                 f'&iiurlwidth=1920&format=json&titles={urllib.parse.quote(title)}')
            p = next(iter(json.loads(_get(u))['query']['pages'].values()))
            ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
            lic = m.get('LicenseShortName', {}).get('value', '')
            if not license_ok(lic):
                sys.exit(f'REFUSED: license "{lic}" is not allowed')
            hits = [dict(id=iid, url=ii.get('thumburl') or ii['url'], license=_clean(lic),
                         author=_clean(m.get('Artist', {}).get('value', '')) or 'unknown',
                         page=ii.get('descriptionurl', ''), source='Wikimedia Commons')]
        meta = {k: hits[0][k] for k in ('id', 'license', 'author', 'source', 'page')}
        url = hits[0]['url']
    data = _get(url)
    open(dest, 'wb').write(data)
    meta['credit'] = credit(meta)
    json.dump(meta, open(os.path.splitext(dest)[0] + '.json', 'w'), indent=1)
    return meta


def credit(m):
    """Short on-screen credit, e.g. 'Photo: CMSEO / Wikimedia Commons, CC BY 4.0'."""
    if m['source'] == 'NASA':
        return 'Photo: NASA'
    a = m['author'] if len(m['author']) <= 34 else m['author'][:31] + '...'
    try:
        a.encode('latin-1')
    except UnicodeEncodeError:  # fonts have no CJK etc.; full name goes into the description
        a = 'see description'
    return f"Photo: {a} / Wikimedia Commons, {m['license']}"


def description_line(img_dir):
    """'Images: A (CC BY 4.0), B (CC BY-SA 4.0) via Wikimedia Commons; NASA' for the description."""
    import glob
    c, nasa = [], False
    for f in sorted(glob.glob(os.path.join(img_dir, '*.json'))):
        m = json.load(open(f))
        if m['source'] == 'NASA': nasa = True
        elif (s := f"{m['author']} ({m['license']})") not in c: c.append(s)
    parts = ([', '.join(c) + ' via Wikimedia Commons'] if c else []) + (['NASA'] if nasa else [])
    return 'Images: ' + '; '.join(parts) if parts else ''


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'search':
        for c in search(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'commons'):
            print(f"{c['id']}\n    {c['w']}x{c['h']}  {c['license']}  by {c['author']}  {c.get('title', '')}")
    elif cmd == 'get':
        print(get(sys.argv[2], sys.argv[3])['credit'])
    elif cmd == 'credits':
        print(description_line(sys.argv[2]))
