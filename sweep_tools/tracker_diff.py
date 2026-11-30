"""Recall check against Heather Flanagan's standards-tracker (CC0 daily CSVs).

    python3 sweep_tools/tracker_diff.py WORK SINCE [UNTIL]

Downloads reports/<date>-ietf-identity-ai-watch.csv for each day into
WORK/dl/tracker/, then lists read_now drafts that are neither tracked nor in
WORK/cand.json (the keyword screen). Those are what our own discovery missed —
on 30 Nov 2026 this is how unstable Datatracker paging was caught.

Schema note (Nov 2026): columns gained versioned_name, version, error, and the
`category` column can hold bucket-like values (ignored_after_review,
adjacent_watchlist). Filter on `bucket`, treat `category` loosely.
The tracker starts 8 Jul 2026 and has its own classifier misses — it is a
cross-check, never a superset.
"""
import csv, datetime, glob, json, os, sys, urllib.request

W = sys.argv[1]
since = datetime.date.fromisoformat(sys.argv[2])
until = datetime.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else datetime.date.today()
D = f'{W}/dl/tracker'; os.makedirs(D, exist_ok=True)
day = since
while day <= until:
    f = f'{D}/{day}.csv'
    if not os.path.exists(f):
        try:
            data = urllib.request.urlopen('https://raw.githubusercontent.com/hlflanagan/standards-tracker/main/'
                                          f'reports/{day}-ietf-identity-ai-watch.csv', timeout=60).read()
            open(f, 'wb').write(data)
        except Exception:
            pass   # no report that day
    day += datetime.timedelta(days=1)
tracked = set(open(f'{W}/tracked_slugs.txt').read().split())
cand = {c[0] for c in json.load(open(f'{W}/cand.json'))} if os.path.exists(f'{W}/cand.json') else set()
rows = {}
for f in sorted(glob.glob(f'{D}/*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        if r['base_name'].startswith('draft-') and r['bucket'] == 'read_now':
            rows[r['base_name']] = r
print(f'{len(glob.glob(D + "/*.csv"))} reports, {len(rows)} read_now drafts')
for b, r in sorted(rows.items()):
    if b not in tracked and b not in cand:
        print(f"{r['category'][:12]:12} {b} | {r['title'][:85]} | score {r['relevance_score']}")
