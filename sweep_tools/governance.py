"""Governance checks that document queries never surface: group state and
charter events, milestones, IETF-meeting minutes, and the state of watched drafts.

    python3 sweep_tools/governance.py groups   [SINCE]          # charter/milestone/state events
    python3 sweep_tools/governance.py milestones GROUP...        # scraped from /group/<g>/about/
    python3 sweep_tools/governance.py minutes  WORK MEETING      # e.g. 127 -> WORK/dl/min/*.txt
    python3 sweep_tools/governance.py drafts   SLUG...           # rev, IESG/RFC-Ed state, became_rfc

AGENTPROTO (chartered 8 Oct 2026) and DAWN (22 Oct 2026) were missed for weeks
because no sweep looked at group state. The milestone API filter errors, hence
the scrape. Minutes `.md` URLs are served as HTML; tags are stripped here.
"""
import html, os, re, sys
from dtlib import get, docs_by_name, state_slugs, became_rfc

GROUPS = ['oauth', 'wimse', 'agentproto', 'dawn', 'webbotauth', 'aipref', 'audit', 'spice', 'scitt', 'rats']
cmd = sys.argv[1]

if cmd == 'groups':
    since = sys.argv[2] if len(sys.argv) > 2 else '2000-01-01'
    for o in get('/api/v1/group/group/?acronym__in=' + ','.join(GROUPS) + '&format=json')['objects']:
        print('GROUP', o['acronym'], o['state'].rstrip('/').split('/')[-1], o['time'][:10], o['charter'])
    for g in GROUPS:
        for e in get(f'/api/v1/group/groupevent/?group__acronym={g}&time__gte={since}&limit=50&format=json')['objects']:
            print(f"  {g:10} {e['time'][:10]} {e['type']:16} {re.sub('<[^>]+>', '', e['desc'])[:160]}")
elif cmd == 'milestones':
    for g in sys.argv[2:]:
        t = get(f'/group/{g}/about/', raw=True)
        i = t.find('Milestones')
        s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t[i:i + 9000])))
        print('==', g, s.split(' IETF IESG IAB')[0][:2000])
elif cmd == 'minutes':
    W, mtg = sys.argv[2], sys.argv[3]
    D = f'{W}/dl/min'; os.makedirs(D, exist_ok=True)
    for o in get(f'/api/v1/doc/document/?name__startswith=minutes-{mtg}-&limit=500&format=json')['objects']:
        if not any(g in o['name'] for g in GROUPS + ['dispatch', 'secdispatch', 'gendispatch']):
            continue
        fn = o.get('uploaded_filename') or f"{o['name']}-{o['rev']}.md"
        t = get(f'/meeting/{mtg}/materials/{fn}', raw=True)
        t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S)
        t = re.sub(r'<br\s*/?>|</p>|</li>|</h\d>', '\n', t); t = re.sub(r'<li[^>]*>', '\n- ', t)
        t = re.sub(r'\n\s*\n+', '\n', html.unescape(re.sub(r'<[^>]+>', '', t)))
        open(f"{D}/{o['name']}.txt", 'w').write(t)
        print(o['name'], len(t), 'chars')
    print('Grep for: adopt|poll|hum|consensus|charter|interim|next step — BoF outcomes are in the AD wrap-up.')
elif cmd == 'drafts':
    docs = docs_by_name(sys.argv[2:])
    for n in sys.argv[2:]:
        o = docs.get(n)
        if not o:
            print(n, 'NOT ON DATATRACKER'); continue
        print(n, o['rev'], o['time'][:10], [f'{t}:{s}' for t, s in state_slugs(o)], 'became', became_rfc(n))
