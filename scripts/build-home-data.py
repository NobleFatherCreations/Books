#!/usr/bin/env python3
"""Builds hub/home-data.json (minified, under 45 KB) for the new homepage from the existing homepage data, sites.json and content/index. Read-only on prose."""
import json, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
old = open(f'{R}/hub/catalogue-redesign.html', encoding='utf-8').read()
hd = json.loads(re.search(r'<script type="application/json" id="home-data">(.*?)</script>', old, re.S).group(1))
cards = [c for c in json.load(open(f'{R}/content/index/smart-cards.json'))['cards'] if c['ground'] and c['cat'] and len(c['ground']) <= 150]
cats = sorted({c['cat'] for c in cards}); by = {}
for c in cards: by.setdefault(c['cat'], []).append(c)
pick = []
for i in range(6):
    for k in cats:
        if i < len(by[k]) and len(pick) < 70: pick.append(by[k][i])
pc = [[c['t'], cats.index(c['cat']), re.sub(r'^\d+-', '', c['at'].split('/')[-1].split('.md')[0]), c['ground']] for c in pick]
g = json.load(open(f'{R}/content/index/graph-coords.json')); tomes = {t['slug']: t for t in json.load(open(f'{R}/content/index/catalogue-index.json'))['tomes']}
URL = {'pattern-decoder': '/playbook', 'sacred-divide': '/faith', 'festie-codex': '/wook', 'festie-bible': '/festival', 'sovereign-divine-feminine': '/feminine', 'fractal': '/fractal', 'fractal-2': '/fractal', 'fractal-entertainment': '/fractal', 'fracture': '/fracture', 'playground-protectors': '/children', 'repair': '/repair', 'loop': '/loop', 'scale': '/scale', 'silence': '/silence', 'longafter': '/longafter', 'atwill': '/atwill', 'slowtake': '/slowtake'}
cl = list(g['clusters'].keys()); col = {v: k for k, v in g['clusters'].items()}
nodes = [[n['id'], 1 if n['t'] == 'v' else 0, round(n['x']), round(n['y']), cl.index(col[n['c']]), (tomes.get(n['id'], {}).get('title') or n['id'].replace('-', ' ')), URL.get(n['id'], '') if n['t'] == 'v' else ''] for n in g['nodes']]
edges = [[a, b, w] for a, b, w in g['edges']]
S = json.load(open(f'{R}/sites.json')); sites = []
for k in ('projects', 'craftBusiness', 'otherLiveSites'):
    for p in S[k]:
        if re.search(r'rose.?lotus', (p.get('title') or '') + (p.get('url') or ''), re.I): continue  # banned mark: not listed on the homepage
        if p.get('title') and p.get('url'): sites.append([p['title'], p.get('tagline', ''), p['url']])
tot = sum(t['chapters'] for t in tomes.values()); words = sum(t['words'] for t in tomes.values())
out = {'stats': {'volumes': len(tomes), 'entries': tot, 'words': words, 'cards': len(json.load(open(f'{R}/content/index/smart-cards.json'))['cards']), 'nodes': len(nodes), 'bridges': 100, 'sites': len(sites)},
       'books': hd['books'], 'tools': hd['tools'], 'situations': hd['situations'], 'cats': cats, 'cards': pc, 'graph': {'clusters': cl, 'nodes': nodes, 'edges': edges}, 'sites': sites}
s = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
open(f'{R}/hub/home-data.json', 'w', encoding='utf-8').write(s)
print(len(s.encode()), out['stats'], len(pc), len(nodes), len(edges))
