"""Non-Datatracker sweep sources: Karl's Control Plane blog, the Mission-Bound
family manifest, and Heather Flanagan's blog.

    python3 sweep_tools/web_sources.py WORK

- Control Plane: RSS (/index.xml) UNION hrefs scraped from /mission-handbook/ and
  /mission-handbook/read/ (handbook chapters are not in the feed). The site
  emits unquoted `href=`; #fragments are stripped (they produced false
  "untracked" hits on 30 Nov 2026). Link liveness: use `curl -sL` (308s).
- Manifest: entries use `slug`; `references` carry the `draft-mcguinness-`
  prefix that MISSION_FAMILY strips. A matching count can hide changed
  references, so they are diffed too — run manifest_sync.py if anything differs.
  Also reports which manifest drafts are now filed on Datatracker.
- Flanagan: /feed/ is the whole archive; newest 8 shown with tracked flags.
"""
import ast, html, json, re, subprocess, sys
from dtlib import docs_by_name

W = sys.argv[1]
B = open('build.py', encoding='utf-8').read()
# curl -sL, not urllib: notes.karlmcguinness.com 308-redirects and urllib does not follow 308
fetch = lambda u: subprocess.run(['curl', '-sfL', '--max-time', '60', u], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
norm = lambda u: u.split('#')[0].rstrip('/').replace('http://', 'https://')

x = fetch('https://notes.karlmcguinness.com/index.xml')
items = re.findall(r'<item>.*?<title>(.*?)</title>.*?<link>(.*?)</link>.*?<pubDate>(.*?)</pubDate>.*?<description>(.*?)</description>', x, re.S)
print(f'== Control Plane RSS: {len(items)} items')
for t, l, d, desc in items:
    if norm(l) not in B:
        print('  NEW', d[:16], html.unescape(t), l)
        print('      ', html.unescape(re.sub(r'<[^>]+>', '', html.unescape(desc)))[:500])
pages = set()
for u in ['https://notes.karlmcguinness.com/mission-handbook/', 'https://notes.karlmcguinness.com/mission-handbook/read/']:
    for m in re.findall(r'href=["\']?([^"\' >]+)', fetch(u)):
        if '/notes/' in m or '/series/' in m:
            pages.add(norm(m if m.startswith('http') else 'https://notes.karlmcguinness.com' + m))
print(f'== Handbook: {len(pages)} pages, untracked:', sorted(p for p in pages if p not in B))

m = json.loads(fetch('https://raw.githubusercontent.com/mcguinness/mission-bound-authorization/main/family-manifest.json'))
P = 'draft-mcguinness-'; s = lambda v: v[len(P):] if v.startswith(P) else v
G = open('build_graph.py', encoding='utf-8').read()
i = G.index('MISSION_FAMILY = {'); j = G.index('\n}\n', i)
fam = ast.literal_eval(G[i + len('MISSION_FAMILY = '):j + 2])
print(f"== Manifest: count {m['count']}, MISSION_FAMILY {len(fam)}")
for d in m['drafts']:
    k = s(d['slug']); refs = sorted(s(r) for r in d.get('references', []) if r.startswith(P))
    cur = fam.get(k)
    if cur is None:
        print('  NEW upstream', k, '(also needs a Mission-Bound tab row)' if d['slug'] not in B else '')
    elif cur[:3] != (d['group'], d['spec_maturity'], d['role']) or sorted(cur[3]) != refs:
        print('  CHANGED', k, set(refs) ^ set(cur[3]))
for k in fam:
    if k not in {s(d['slug']) for d in m['drafts']}:
        print('  GONE upstream', k)
filed = docs_by_name([d['slug'] for d in m['drafts']])
print('  on Datatracker:', sorted(filed), '— move any newly filed row out of the Mission-Bound tab')

x = fetch('https://sphericalcowconsulting.com/feed/')
posts = re.findall(r'<item>.*?<title>(.*?)</title>.*?<link>(.*?)</link>.*?<pubDate>(.*?)</pubDate>.*?<description>(.*?)</description>', x, re.S)
print(f'== Flanagan: {len(posts)} posts; newest:')
for t, l, d, desc in posts[:8]:
    desc = html.unescape(re.sub(r'<[^>]+>', '', desc.replace('<![CDATA[', '').replace(']]>', '')))
    desc = re.sub(r'The post .* appeared first on Spherical Cow Consulting\.', '', desc).strip()
    print(' ', d[:16], 'TRACKED' if norm(l) in B else 'new    ', html.unescape(t), l)
    print('      ', desc[:300])
