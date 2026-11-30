"""Full state audit of every tracked Datatracker row: revision drift, title
changes, expiry, Replaced, and RFC publication.

    python3 sweep_tools/revcheck.py WORK

Needs WORK/rows.json (corpus_rows.py). Writes WORK/dl/tracked_dt.json and
WORK/revdiff.json, and prints:
  STALE   rows whose highest recorded -NN is behind Datatracker (gap>1 rows also
          need their abstract re-diffed against the summary — still a manual step)
  TITLE   rows whose title no longer matches Datatracker (decide: substantive
          retitle -> re-derive summary too; cosmetic -> title only; skip rows
          carrying deliberate annotations like '(ID-JAG)' or '(SUPERSEDED)')
  EXPIRED untagged expirations   REPL Replaced drafts   RFC drafts that became RFCs
The revision regex allows bold markers (`**-17`): the first version missed them
and flagged fresh rows as stale.
"""
import json, re, sys
from dtlib import docs_by_name, draft_state, became_rfc, replaced_by, save

W = sys.argv[1]
rows = json.load(open(f'{W}/rows.json'))
names = [k for k in rows if k.startswith('draft-')]
dt = docs_by_name(names)
save(dt, f'{W}/dl/tracked_dt.json')
norm = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower())
out = []
for n in sorted(names):
    o = dt.get(n)
    if not o:
        print('NOT ON DATATRACKER', n); continue
    r = rows[n]; cur = int(o['rev'])
    txt = f"{r['title']} {r['comments']}"
    revs = [int(x) for x in re.findall(r'(?<![\w-])\**-(\d\d)\b', txt)] + \
           [int(x) for x in re.findall(re.escape(n) + r'-(\d\d)\b', txt)]
    hi = max(revs) if revs else None
    st = draft_state(o)
    out.append(dict(n=n, tab=r['tab'], cur=cur, hi=hi, gap=cur - (hi if hi is not None else -1),
                    time=o['time'][:10], exp=(o['expires'] or '')[:10], state=st))
    row_title = r['title'].split(' — ', 1)[-1]
    if norm(row_title) != norm(o['title']):
        print(f'TITLE   {n}\n          row: {row_title[:110]}\n          dt : {o["title"][:110]}')
    if st == 'expired' and 'xpired' not in r['comments'] and 'EXPIRED' not in r['comments']:
        print(f'EXPIRED {n} (expired {o["expires"][:10]}) — untagged')
    if st == 'repl':
        print(f'REPL    {n} -> {replaced_by(n)}  (successor tracked? then delete + SUPERSEDES note; else rename in place)')
    if st == 'rfc':
        print(f'RFC     {n} -> {became_rfc(n)}  (move to Published RFCs; check for curated graph edges first)')
save(out, f'{W}/revdiff.json')
stale = sorted((x for x in out if x['gap'] > 0), key=lambda x: -x['gap'])
print(f'STALE   {len(stale)} of {len(out)} rows ({sum(1 for x in stale if x["gap"] > 1)} by more than one revision)')
for x in stale:
    print(f"        {x['n']} now -{x['cur']:02d}, row records {x['hi']}")
