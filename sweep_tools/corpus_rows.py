"""Snapshot what the corpus tracks, from workbook ROW URLS (not from slug mentions
anywhere in build.py — ~100 slugs appear only in comments as dropped or
cross-referenced drafts, and counting them as tracked hides candidates).

    ./.venv/bin/python sweep_tools/corpus_rows.py WORK

Writes WORK/rows.json: {slug-or-url: {tab, title, summary, url, org, comments}}
and WORK/tracked_slugs.txt (draft slugs with a row). Needs openpyxl (.venv).
Run after `build.py`, so the workbook matches build.py.
"""
import json, re, sys
import openpyxl

W = sys.argv[1]
wb = openpyxl.load_workbook('delegated_authorization_research.xlsx', read_only=True)
rows = {}
for ws in wb.worksheets:
    if ws.title == 'Index':
        continue
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r or not r[3]:
            continue
        url = str(r[3]).strip()
        # rev-suffixed and /doc/html/ URLs must normalise to the bare slug
        m = re.search(r'datatracker\.ietf\.org/doc/(?:html/)?((?:draft|bofreq|charter)-[a-z0-9-]+?)(?:-\d\d)?/?$', url)
        key = m.group(1) if m else url
        rows[key] = dict(tab=ws.title, title=r[1], summary=r[2] or '', url=url, org=r[4], comments=r[5] or '')
json.dump(rows, open(f'{W}/rows.json', 'w'), indent=1, ensure_ascii=False)
slugs = sorted(k for k in rows if k.startswith('draft-'))
open(f'{W}/tracked_slugs.txt', 'w').write('\n'.join(slugs) + '\n')
print(len(rows), 'rows;', len(slugs), 'Datatracker draft rows')
