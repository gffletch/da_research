"""Keyword-screen the window's untracked drafts on title + abstract.

    python3 -I sweep_tools/filter.py WORK > WORK/candidates.txt

Needs WORK/dl/recent.json (fetch_recent.py) and WORK/tracked_slugs.txt
(corpus_rows.py). Writes WORK/cand.json. Prints 'strong' candidates (agent /
delegation / OAuth-family signal) first, then 'weak' ones (only generic hits
like authoriz/receipt/audit) — skim both; take-in-full co-authorships have
turned up in the weak list (ashcroft-approval-record, wei-schrock-…).
Triage by hand against the curation bar in CLAUDE.md.
"""
import json, re, sys

W = sys.argv[1]
docs = json.load(open(f'{W}/dl/recent.json'))
tracked = set(open(f'{W}/tracked_slugs.txt').read().split())
KW = re.compile(r'\bagent|agentic|delegat|on behalf|authoriz|authoris|oauth|consent|mandate|attenuat|'
                r'capabilit(y|ies) token|principal|workload identit|wimse|mcp\b|model context protocol|a2a\b|'
                r'receipt|provenance|accountab|non-human|bot auth|web ?bot|llm|\bai\b|artificial intelligence|'
                r'transaction token|token exchange|gnap|authzen|verifiable credential|sd-jwt|payment|x402|audit', re.I)
STRONG = re.compile(r'agent|delegat|on behalf|oauth|mandate|attenuat|wimse|mcp|a2a|llm|\bai\b|artificial|gnap|'
                    r'authzen|non-human|bot|consent|transaction token|token exchange|x402', re.I)
cand = []
for d in docs:
    if d['name'] in tracked:
        continue
    hits = sorted({m.group(0).lower() for m in KW.finditer((d['title'] or '') + ' ' + (d['abstract'] or ''))})
    if hits:
        cand.append((d['name'], d['rev'], d['time'][:10], d['title'], hits))
json.dump(cand, open(f'{W}/cand.json', 'w'), indent=0)
strong = [c for c in cand if any(STRONG.search(h) for h in c[4])]
weak = [c for c in cand if c not in strong]
print(f'# {len(docs)} drafts in window, {len(cand)} untracked keyword hits ({len(strong)} strong, {len(weak)} weak)')
for n, r, t, ti, h in sorted(strong):
    print(f'{n}-{r} {t} | {ti[:110]}')
print('# ---- weak-only')
for n, r, t, ti, h in sorted(weak):
    print(f'{n}-{r} | {ti[:80]} | {",".join(h)}')
