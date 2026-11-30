"""Fetch everything needed to write rows for the drafts you decided to add.

    python3 sweep_tools/picks.py WORK

Reads WORK/picks.txt (one slug per line, with or without `draft-`). Writes
WORK/picks.json (title, abstract, rev, states, replaces, authors) and
WORK/meta.json (revision dates for picks AND for every stale row in
WORK/revdiff.json, plus author names). Prints a triage view with the
`replaces` relation — a pick that replaces a tracked row is a rename in place,
not an addition.
"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from dtlib import docs_by_name, replaces, authors, rev_date, person_name, draft_state, save

W = sys.argv[1]
tracked = set(open(f'{W}/tracked_slugs.txt').read().split())
names = [l.strip() if l.strip().startswith('draft-') else 'draft-' + l.strip()
         for l in open(f'{W}/picks.txt') if l.strip() and not l.startswith('#')]
docs = docs_by_name(names)
res = {}
for n in names:
    o = docs.get(n)
    if not o:
        print('NOT FOUND', n); continue
    res[n] = dict(title=o['title'], abstract=o['abstract'], rev=o['rev'], time=o['time'][:10],
                  expires=(o['expires'] or '')[:10], states=o['states'], state=draft_state(o),
                  replaces=replaces(n), authors=authors(n), tracked=n in tracked)
save(res, f'{W}/picks.json')

jobs = {n: d['rev'] for n, d in res.items()}
if os.path.exists(f'{W}/revdiff.json'):
    for x in json.load(open(f'{W}/revdiff.json')):
        if x['gap'] > 0:
            jobs[x['n']] = f"{x['cur']:02d}"
with ThreadPoolExecutor(6) as ex:
    dates = dict(ex.map(lambda kv: (kv[0], rev_date(*kv)), jobs.items()))
pids = sorted({a[0] for d in res.values() for a in d['authors']})
with ThreadPoolExecutor(6) as ex:
    people = dict(ex.map(lambda p: (p, person_name(p)), pids))
save({'dates': dates, 'people': people}, f'{W}/meta.json')

for n, d in res.items():
    rep = [f"{r}{' (TRACKED -> rename in place)' if r in tracked else ''}" for r in d['replaces']]
    print(f"## {n}-{d['rev']} {dates.get(n)} {d['state']}{' TRACKED' if d['tracked'] else ''} replaces={rep}")
    print('   ', d['title']); print('   ', ' '.join((d['abstract'] or '').split())[:500])
print(len(res), 'picks;', sum(1 for v in dates.values() if not v), 'missing revision dates')
