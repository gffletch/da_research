"""Pull every draft Datatracker touched in the sweep window.

    python3 -I sweep_tools/fetch_recent.py WORK SINCE [UNTIL]     # dates YYYY-MM-DD

SINCE = the last *document* sweep (not the last list check: the 2 Nov 2026
list checks left 28 Oct–2 Nov un-swept). `time` also moves on expiry, so the
window pulls in old drafts that just expired; date rows from rev_date(), not time.
Writes WORK/dl/recent.json.
"""
import sys
from dtlib import get_all, save, work

W = work(sys.argv[1]); since = sys.argv[2]; until = sys.argv[3] if len(sys.argv) > 3 else None
q = f'/api/v1/doc/document/?type=draft&time__gte={since}' + (f'&time__lt={until}' if until else '')
docs = get_all(q)
keep = ('name', 'title', 'abstract', 'rev', 'time', 'expires', 'group', 'states', 'pages')
out = {d['name']: {k: d.get(k) for k in keep} for d in docs}
save(list(out.values()), f'{W}/dl/recent.json')
print(len(docs), 'fetched,', len(out), 'distinct')   # these must match; if not, paging is broken
