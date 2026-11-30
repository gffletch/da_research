"""IETF mailing lists over anonymous IMAP (the mailarchive web export is
Cloudflare-challenged and returns HTML to curl).

    python3 sweep_tools/lists.py fetch   WORK SINCE          # SINCE like 02-Nov-2026
    python3 sweep_tools/lists.py summary WORK                # thread counts + untracked drafts named
    python3 sweep_tools/lists.py thread  WORK LIST REGEX [N] # read a thread, quotes stripped
    python3 sweep_tools/lists.py chairs  WORK                # chair / IESG / adoption / charter mail

Folder names that exist: oauth, wimse, audit, agentproto, web-bot-auth,
dispatch (`aipref` and `webbotauth` do not). Quoted (>) lines are stripped
before extracting draft names, and line-wrapped slugs are rejoined — a wrapped
name arrives truncated (`draft-uppalapati-wimse-pq`). Re-diff every
hand-resolved slug against the corpus before adding it.
"""
import email, imaplib, json, re, sys
from collections import Counter, defaultdict
from email.header import decode_header, make_header

LISTS = ['oauth', 'wimse', 'audit', 'agentproto', 'web-bot-auth', 'dispatch']
cmd, W = sys.argv[1], sys.argv[2]
P = f'{W}/dl/lists.json'


def unquoted(body):
    b = '\n'.join(l for l in body.splitlines() if not l.lstrip().startswith('>') and l.strip())
    return re.split(r'\n(On .{5,120}wrote:|_{10,}|-----Original)', b)[0]


if cmd == 'fetch':
    since = sys.argv[3]; out = {}
    for lst in LISTS:
        M = imaplib.IMAP4_SSL('imap.ietf.org', 993); M.login('anonymous', 'anonymous')
        if M.select(f'"Shared Folders/{lst}"', readonly=True)[0] != 'OK':
            print(lst, 'no such folder'); continue
        msgs = []
        for i in M.search(None, 'SINCE', since)[1][0].split():
            m = email.message_from_bytes(M.fetch(i, '(RFC822)')[1][0][1])
            body = ''
            for part in m.walk():
                if part.get_content_type() == 'text/plain':
                    try:
                        body += part.get_payload(decode=True).decode(part.get_content_charset() or 'utf-8', 'replace')
                    except Exception:
                        pass
            msgs.append({'subject': str(make_header(decode_header(m.get('Subject', '')))),
                         'from': str(make_header(decode_header(m.get('From', '')))),
                         'date': m.get('Date'), 'body': body})
        out[lst] = msgs; print(lst, len(msgs)); M.logout()
    json.dump(out, open(P, 'w'))
    sys.exit()

L = json.load(open(P))
if cmd == 'summary':
    tracked = set(open(f'{W}/tracked_slugs.txt').read().split())
    ment = defaultdict(set)
    for lst, msgs in L.items():
        subj = Counter()
        for m in msgs:
            body = re.sub(r'-\n\s*', '-', unquoted(m['body']))         # rejoin wrapped slugs
            for d in re.findall(r'draft-[a-z0-9]+(?:-[a-z0-9]+)+', (body + ' ' + m['subject']).lower()):
                ment[re.sub(r'-\d\d$', '', d)].add(lst)
            s = re.sub(r'^(re|fwd?|aw):\s*', '', re.sub(r'\[[^\]]+\]\s*', '', m['subject']), flags=re.I)
            subj[' '.join(s.split())[:110]] += 1
        print(f'===== {lst} ({len(msgs)})')
        for s, c in subj.most_common(40):
            print(f'{c:3} {s}')
    print('===== untracked drafts named in posts (truncated names are line-wrap artifacts)')
    for d in sorted(ment):
        if d not in tracked:
            print(d, sorted(ment[d]))
elif cmd == 'thread':
    lst, pat = sys.argv[3], re.compile(sys.argv[4], re.I); n = int(sys.argv[5]) if len(sys.argv) > 5 else 1500
    for m in L[lst]:
        if pat.search(m['subject']):
            print('###', (m['date'] or '')[:22], '|', m['from'][:40], '|', ' '.join(m['subject'].split())[:90])
            print(unquoted(m['body'])[:n]); print()
elif cmd == 'chairs':
    who = re.compile(r'chair|iesg|secretariat|ietf-announce|datatracker', re.I)
    what = re.compile(r'call for adoption|adoption call|wglc|last call|charter|minutes|interim|milestone|IESG|approved|BoF', re.I)
    for lst, msgs in L.items():
        for m in msgs:
            if who.search(m['from']) or what.search(m['subject']):
                print('###', lst, (m['date'] or '')[:16], '|', m['from'][:35], '|', ' '.join(m['subject'].split())[:90])
