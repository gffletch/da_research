"""Write a sweep's decisions into build.py: new rows, renames in place, RFC
moves, retitles, revision refresh notes, expiry tags and governance notes.

    python3 sweep_tools/apply.py WORK sweep_tools/sweeps/notes_YYYY_MM_DD.py [BUILD_PY]

Inputs: WORK/picks.json + WORK/meta.json (picks.py), WORK/revdiff.json +
WORK/dl/tracked_dt.json (revcheck.py), and a per-sweep NOTES module holding the
hand-written narration and decisions (see sweeps/notes_2026_11_30.py for every
field). Edits build.py in place; then run build.py, validate.py and the graph.

Footguns this script handles (each bit once):
- `ast` col offsets are UTF-8 BYTE offsets, so edits are applied to bytes.
- Several edits to one tuple element (rename + refresh + note) are keyed by span,
  last write wins, with the text accumulated in the row's value list.
- The "was '<old title>'" note uses the title from the original source.
- Before running, retarget curated graph nodes for any RENAMES / RFC_MOVES whose
  node has `origin: curated` (check agent_authz_graph.json), or the rebuild forks.
- Afterwards update the Index-tab description strings in build.py by hand.
"""
import ast, importlib.util, json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from dtlib import fmt_date, clean_abstract

W, NOTES = sys.argv[1], sys.argv[2]
BUILD = sys.argv[3] if len(sys.argv) > 3 else 'build.py'
spec = importlib.util.spec_from_file_location('notes', NOTES); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
SW = f'**Added {N.SWEEP} sweep.**'

SRC = open(BUILD, encoding='utf-8').read(); B = SRC.encode('utf-8'); tree = ast.parse(SRC)
line_off = [0]
for ln in B.split(b'\n'):
    line_off.append(line_off[-1] + len(ln) + 1)
off = lambda lineno, col: line_off[lineno - 1] + col

picks = json.load(open(f'{W}/picks.json'))
meta = json.load(open(f'{W}/meta.json')); dates, people = meta['dates'], meta['people']
dt = json.load(open(f'{W}/dl/tracked_dt.json'))
rev = {x['n']: x for x in json.load(open(f'{W}/revdiff.json'))}

rows = {}
for node in ast.walk(tree):
    if isinstance(node, ast.Tuple) and len(node.elts) == 5 and all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in node.elts):
        url = node.elts[2].value.strip()
        m = re.search(r'datatracker\.ietf\.org/doc/(?:html/)?((?:draft|bofreq)-[a-z0-9-]+?)(?:-\d\d)?/?$', url)
        rows.setdefault(m.group(1) if m else url, {'node': node, 'vals': [e.value for e in node.elts],
                                                   'orig': [e.value for e in node.elts]})
edits, elt_edits, pending = [], {}, {}

def set_elt(key, i, val):
    r = rows[key]; e = r['node'].elts[i]; r['vals'][i] = val
    elt_edits[(off(e.lineno, e.col_offset), off(e.end_lineno, e.end_col_offset))] = repr(val).encode('utf-8')

def note(key, text):
    pending.setdefault(key, []).append(text)

# 1. renames in place (successor not previously tracked)
for old, (new, org, text) in N.RENAMES.items():
    p = picks[new]
    set_elt(old, 0, f"{new} — {p['title']}"); set_elt(old, 1, clean_abstract(p['abstract']))
    set_elt(old, 2, f'https://datatracker.ietf.org/doc/{new}/')
    if org:
        set_elt(old, 3, org)
    set_elt(old, 4, f"Revision -{p['rev']}, {fmt_date(dates[new])}. " + text + rows[old]['orig'][4])
    rows[new] = rows.pop(old); rev.pop(old, None)

# 2. drafts that became RFCs: delete the draft row, insert an RFC row after the newest RFC
rfc_new = []
for slug, (title, url, text) in getattr(N, 'RFC_MOVES', {}).items():
    r = rows[slug]; n = r['node']
    st, en = off(n.lineno, 0), off(n.end_lineno, n.end_col_offset)
    en += 1 if B[en:en + 1] == b',' else 0
    en += 1 if B[en:en + 1] == b'\n' else 0
    edits.append((st, en, b'')); rev.pop(slug, None)
    rfc_new.append((title, r['orig'][1], url, r['orig'][3], text + ' Previous row history: ' + r['orig'][4]))

# 3. retitles (title always prefixed by the slug, so graph node ids do not fork)
for slug in N.SUBSTANTIVE + N.TITLE_ONLY:
    k = 'draft-' + slug
    if k not in rows:
        print('MISSING row for retitle', k); continue
    set_elt(k, 0, f"{k} — {dt[k]['title']}")
    if slug in N.SUBSTANTIVE:
        set_elt(k, 1, clean_abstract(dt[k]['abstract']))
        was = rows[k]['orig'][0].split(' — ', 1)[-1]
        note(k, f"**Retitled {N.SWEEP}** (was '{was}' — see git history); title and summary re-derived from the current Datatracker abstract.")

# 4. revision refresh, expiry tags, governance notes
nref = 0
for k, x in rev.items():
    if k not in rows:
        continue
    if x['gap'] > 0:
        note(k, f"**Refreshed {N.SWEEP} (full revision check):** now -{x['cur']:02d} ({fmt_date(dates[k])})"
                + (f", up from the -{x['hi']:02d} this row last recorded." if x['hi'] is not None else '.'))
        nref += 1
    c = rows[k]['orig'][4]
    if x.get('state') == 'expired' and 'xpired' not in c and 'EXPIRED' not in c:
        note(k, f"**EXPIRED on Datatracker** (expired {fmt_date(dt[k]['expires'])}; checked {N.SWEEP}) — kept in the corpus deliberately; an expired draft is still evidence of what was proposed.")
for k, t in N.GOVNOTE.items():
    if t:
        note(k, t)
for k, adds in pending.items():
    if k not in rows:
        print('MISSING row for note', k); continue
    set_elt(k, 4, rows[k]['vals'][4].rstrip() + ' ' + ' '.join(adds))

# 5. new rows
def who(p):
    a = [f'{people[pid]} ({aff})' if aff else people[pid] for pid, aff in p['authors']]
    return ('Authors ' if len(a) > 1 else 'Author ') + ', '.join(a[:4]) + (' et al.' if len(a) > 4 else '')

def new_row(slug, text):
    k = 'draft-' + slug; p = picks[k]
    exp = f" **Already EXPIRED when added** (expired {fmt_date(p['expires'])}) — kept per the standing rule." if p.get('state') == 'expired' else ''
    return (f"{k} — {p['title']}", clean_abstract(p['abstract']), f'https://datatracker.ietf.org/doc/{k}/',
            'IETF (individual)', f"Revision -{p['rev']}, {fmt_date(dates[k])}. {SW} {who(p)}. {text}{exp}")

def ser(rs):
    return ''.join('    (' + ',\n     '.join(repr(v) for v in r) + '),\n' for r in rs)

gov = list(N.CHARTERS) + [new_row(s, t) for s, t in N.GOV if t]
gen = [new_row(s, N.GEN[s]) for s in sorted(N.GEN)]
block = f'    # ---- {N.GOV_HEADING} ----\n' + ser(gov) + f'    # ---- {N.GEN_HEADING} ----\n' + ser(gen)
pos = B.index(b']\nmake_sheet("Active IETF Drafts"'); edits.append((pos, pos, block.encode('utf-8')))
if rfc_new:
    first = next(n for n in ast.walk(tree) if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'rfc_rows').value.elts[0]
    p = off(first.end_lineno, first.end_col_offset) + 2      # past '),\n'
    edits.append((p, p, ('\n' + ser(rfc_new)).encode('utf-8')))

def blog(lst, site):
    return [(t, s, u, 'Industry blog (Independent)', f'Published {d} on {site}. {SW} {nt}') for t, u, d, s, nt in lst]
if N.INDUSTRY_KARL:
    p = B.index(N.KARL_INSERT_BEFORE.encode('utf-8'))
    edits.append((p, p, (f'    # ---- {N.KARL_HEADING} ----\n' + ser(blog(N.INDUSTRY_KARL, 'Control Plane (notes.karlmcguinness.com)'))).encode('utf-8')))
if N.INDUSTRY_FLANAGAN:
    p = B.index(b']\nmake_sheet("Industry & Implementations"')
    edits.append((p, p, (f'    # ---- {N.FLANAGAN_HEADING} ----\n' + ser(blog(N.INDUSTRY_FLANAGAN,
        'Spherical Cow Consulting (sphericalcowconsulting.com). Heather Flanagan — tracked as a bellwether source.'))).encode('utf-8')))

# apply bottom-up
edits += [(a, b, v) for (a, b), v in elt_edits.items()]
edits.sort(key=lambda e: (e[0], e[1]))
for a, b2 in zip(edits, edits[1:]):
    assert a[1] <= b2[0], ('overlapping edits', a[:2], b2[:2])
out = bytearray(B)
for s, e, nb in sorted(edits, key=lambda e: e[0], reverse=True):
    out[s:e] = nb
open(BUILD, 'wb').write(bytes(out))
print(f'refreshed {nref} | rows with notes {len(pending)} | new draft rows {len(gov) + len(gen)} | '
      f'RFC moves {len(rfc_new)} | blog rows {len(N.INDUSTRY_KARL) + len(N.INDUSTRY_FLANAGAN)}')
