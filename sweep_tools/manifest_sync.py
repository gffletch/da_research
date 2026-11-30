"""Regenerate MISSION_FAMILY in build_graph.py from the upstream manifest.
Regenerating the whole dict is safer than patching it (CLAUDE.md).

    python3 sweep_tools/manifest_sync.py "re-synced 30 Nov 2026"

Tuple slots: (group, spec_maturity, role, sorted references) with the shared
`draft-mcguinness-` prefix stripped from keys and references. The comment-header
phrase in parentheses is replaced with the argument. Rebuild the graph after,
and explain the change in `composes` edges.
"""
import json, re, sys, urllib.request

m = json.loads(urllib.request.urlopen(
    'https://raw.githubusercontent.com/mcguinness/mission-bound-authorization/main/family-manifest.json', timeout=60).read())
P = 'draft-mcguinness-'; s = lambda v: v[len(P):] if v.startswith(P) else v
src = open('build_graph.py', encoding='utf-8').read()
i = src.index('MISSION_FAMILY = {'); j = src.index('\n}\n', i) + 3
lines = ['MISSION_FAMILY = {']
for d in m['drafts']:
    refs = sorted(s(r) for r in d.get('references', []) if r.startswith(P))
    lines.append(f"    {s(d['slug'])!r}: ({d['group']!r}, {d['spec_maturity']!r}, {d['role']!r}, {refs!r}),")
lines.append('}\n')
src = src[:i] + '\n'.join(lines) + src[j:]
if len(sys.argv) > 1:
    src = re.sub(r'\(re-synced [^)]*\)', f'({sys.argv[1]}; {len(m["drafts"])} drafts)', src, count=1)
open('build_graph.py', 'w', encoding='utf-8').write(src)
print(len(m['drafts']), 'entries written')
