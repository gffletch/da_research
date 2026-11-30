"""Shared helpers for the sweep tools.

Every script takes WORK (a scratch directory, never the repo) as its first
argument. Downloads go under WORK/dl/. Run the scripts from the repo root.
Datatracker quirks encoded here are documented in the session memory
`da-research-sweep-pitfalls` and in CLAUDE.md.
"""
import json, os, re, time, urllib.request

DT = 'https://datatracker.ietf.org'


def get(path, raw=False, tries=8):
    """GET a Datatracker API path (or full URL), retrying 502s and non-JSON replies.

    Never treat a failed fetch as an empty result: this raises instead.
    """
    url = path if path.startswith('http') else DT + path
    last = None
    for a in range(tries):
        try:
            body = urllib.request.urlopen(url, timeout=60).read()
            if raw:
                return body.decode('utf-8', 'replace')
            d = json.loads(body)
            if 'objects' in d or 'name' in d or 'meta' in d:
                return d
        except Exception as e:  # noqa: BLE001 — retry everything, report the last
            last = e
        time.sleep(2 + a)
    raise RuntimeError(f'Datatracker fetch failed after {tries} tries: {url} ({last})')


def get_all(path, page=200):
    """Page through a tastypie listing. Adds order_by=id: unordered offset paging
    returns duplicates and silently drops documents (30 Nov 2026)."""
    sep = '&' if '?' in path else '?'
    if 'order_by=' not in path:
        path += sep + 'order_by=id'
        sep = '&'
    out, off = [], 0
    while True:
        d = get(f'{path}{sep}limit={page}&offset={off}&format=json')
        out += d['objects']
        if not d['meta']['next']:
            return out
        off += page


def docs_by_name(names, batch=25):
    """Fetch document records for slugs in name__in batches of ~25."""
    names = sorted(set(names))
    res = {}
    for i in range(0, len(names), batch):
        d = get('/api/v1/doc/document/?name__in=' + ','.join(names[i:i + batch]) + '&limit=100&format=json')
        for o in d['objects']:
            res[o['name']] = o
    return res


_STATES = None


def state_slugs(doc):
    """Resolve a document's numeric state URIs to (type, slug) pairs.
    Don't guess what the ids mean — they are looked up here."""
    global _STATES
    if _STATES is None:
        _STATES = {o['resource_uri']: (o['type'].rstrip('/').split('/')[-1], o['slug'])
                   for o in get('/api/v1/doc/state/?limit=1000&format=json')['objects']}
    return [_STATES.get(s, ('?', s)) for s in doc.get('states', [])]


def draft_state(doc):
    """'active' | 'expired' | 'repl' | 'rfc' | ... for the draft state machine."""
    for t, s in state_slugs(doc):
        if t == 'draft':
            return s
    return '?'


def rev_date(name, rev):
    """Date a revision from its new-revision docevent — NOT from document `time`,
    which any later event (expiry, a replaces change) moves."""
    d = get(f'/api/v1/doc/newrevisiondocevent/?doc__name={name}&rev={rev}&format=json')
    return d['objects'][0]['time'][:10] if d['objects'] else None


def replaces(name):
    d = get(f'/api/v1/doc/relateddocument/?source__name={name}&relationship__slug=replaces&format=json')
    return [o['target'].rstrip('/').split('/')[-1] for o in d['objects']]


def replaced_by(name):
    d = get(f'/api/v1/doc/relateddocument/?target__name={name}&relationship__slug=replaces&format=json')
    return [o['source'].rstrip('/').split('/')[-1] for o in d['objects']]


def became_rfc(name):
    d = get(f'/api/v1/doc/relateddocument/?source__name={name}&relationship__slug=became_rfc&format=json')
    return [o['target'].rstrip('/').split('/')[-1] for o in d['objects']]


def authors(name):
    """[(person_id, affiliation)] — settle authorship by person id, never by slug."""
    d = get(f'/api/v1/doc/documentauthor/?document__name={name}&format=json')
    return [(o['person'].rstrip('/').split('/')[-1], o['affiliation']) for o in d['objects']]


def person_name(pid):
    return get(f'/api/v1/person/person/{pid}/?format=json')['name']


def fmt_date(s):
    import datetime
    d = datetime.date.fromisoformat(s[:10])
    return f"{d.day} {d.strftime('%b')} {d.year}"


def clean_abstract(a, limit=780):
    """Collapse whitespace, rejoin line-wrap hyphens ('agent-to- tool'), trim at a sentence."""
    a = re.sub(r'\s+', ' ', a or '').strip()
    a = re.sub(r'(\w)- (?=[a-z])', r'\1-', a)
    if len(a) <= limit:
        return a
    cut = a[:limit]
    i = cut.rfind('. ')
    return cut[:i + 1] if i > 200 else cut.rstrip() + '…'


def work(path):
    os.makedirs(os.path.join(path, 'dl'), exist_ok=True)
    return path


def load(path):
    return json.load(open(path))


def save(obj, path):
    json.dump(obj, open(path, 'w'), indent=1, ensure_ascii=False)
