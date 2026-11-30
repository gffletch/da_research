"""Enumerate take-in-full authors by PERSON ID (co-authored drafts under other
slugs are invisible to prefix queries), plus prefix checks for families
without a known id, and diff against the corpus.

    python3 -I sweep_tools/authors.py WORK

Output includes Replaced predecessors and decades-old drafts (Hardt's 2010s
OAuth work) — check state/date before calling anything a gap.
Keep PERSONS in sync with the author list in CLAUDE.md. Morrison (161913) is
pick-on-merit since 30 Nov 2026 — still enumerated so new drafts get a decision,
but untracked Morrison slugs are expected; record drops on the
`morrison-mcp-dns-discovery` row.
"""
import sys
from dtlib import get, docs_by_name, draft_state

W = sys.argv[1]
tracked = set(open(f'{W}/tracked_slugs.txt').read().split())
PERSONS = {'mcguinness': 141623, 'schrock': 163567, 'morrison': 161913, 'sato': 162704,
           'sharif': 161179, 'hardt': 110961, 'drake': 160218}
PREFIXES = ['ruvalcaba', 'kavian', 'hopley', 'vauban', 'skyfire', 'nhe', 'ietf-wimse', 'ietf-webbotauth',
            'ietf-aipref', 'ietf-agentproto', 'ietf-dawn', 'ietf-audit', 'zambo', 'gilda', 'niyikiza', 'asor',
            'hulea', 'jackson-wimse', 'gruszka']
for who, pid in PERSONS.items():
    d = get(f'/api/v1/doc/documentauthor/?person={pid}&limit=1000&format=json')
    names = sorted({o['document'].rstrip('/').split('/')[-1] for o in d['objects']} )
    names = [n for n in names if n.startswith('draft-')]
    miss = [n for n in names if n not in tracked]
    docs = docs_by_name(miss) if miss else {}
    print(f'{who} (person {pid}): {len(names)} drafts, untracked:')
    for n in miss:
        o = docs.get(n)
        print(f'    {n}-{o["rev"]} {o["time"][:10]} {draft_state(o)}' if o else f'    {n} (no record)')
for pre in PREFIXES:
    d = get(f'/api/v1/doc/document/?name__contains={pre}&type=draft&limit=500&format=json')
    un = [(o['name'], o['rev'], o['time'][:10]) for o in d['objects']
          if o['name'].startswith('draft-' + pre) and o['name'] not in tracked]
    print(f'{pre}: {len(d["objects"])} matches, untracked {un}')
# ietf-oauth-* is tracked selectively on purpose (most became RFCs) — do not "complete" it.
