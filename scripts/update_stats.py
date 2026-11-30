#!/usr/bin/env python3
"""Refresh stats.json from public store pages. Keeps old values when parsing fails."""
import json, re, urllib.request, datetime, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'stats.json'
PLAY = 'https://play.google.com/store/apps/details?id=com.gulfnurse.nursejobsgulf&hl=en&gl=US'
IOS = 'https://itunes.apple.com/lookup?id=6811612848'
def get(u):
    r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(r, timeout=30).read().decode('utf-8', 'ignore')
s = json.loads(P.read_text())
try:
    h = get(PLAY)
    m = re.search(r'([\d][\d.,]*[KMB]?\+)\s*(?:<[^>]*>\s*)*Downloads', h)
    if m: s['downloads'] = m.group(1)
    m = re.search(r'"ratingValue"\s*:\s*"?([\d.]+)', h)
    if m: s['play_rating'] = float(m.group(1))
except Exception as e:
    print('play failed', e)
try:
    j = json.loads(get(IOS))
    if j.get('results'):
        s['ios_rating'] = j['results'][0].get('averageUserRating')
except Exception as e:
    print('ios failed', e)
s['updated'] = datetime.date.today().isoformat()
P.write_text(json.dumps(s, ensure_ascii=False) + '\n')
print(s)
