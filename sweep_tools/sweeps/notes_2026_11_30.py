"""Narration and decisions for the 30 Nov 2026 sweep — the worked example of a
NOTES module for sweep_tools/apply.py. Copy it to notes_YYYY_MM_DD.py for the
next sweep and replace every field. Field reference:

  SWEEP            date label used in all generated notes
  RENAMES          {old_slug: (new_slug, new_org_or_None, prefix_text)} — rename in
                   place when a pick REPLACES a tracked row (successor not tracked)
  RFC_MOVES        {draft_slug: (rfc_title, rfc_url, comment_text)}
  CHARTERS         ready-made 5-tuples (title, summary, url, org, comments)
  GOV              [(slug_without_draft, comment)] — governance/take-in-full block, in order
  GEN              {slug_without_draft: comment} — general block, sorted alphabetically
  GOVNOTE          {row_key: text} appended to existing rows' comments
  SUBSTANTIVE      retitle AND re-derive summary;  TITLE_ONLY  retitle only
  INDUSTRY_KARL / INDUSTRY_FLANAGAN  [(title, url, date, summary, comment)]
  *_HEADING, KARL_INSERT_BEFORE      block comments and the anchor for Karl's posts
"""

# ---- new drafts: governance / take-in-full block (order kept) ----
GOV = [
 ("ietf-agentproto-usecases-requirements", None),  # handled as rename
 ("mcguinness-oauth-grant-catalog", "Take-in-full (McGuinness, person 141623), found by person-id enumeration. A relationship-specific catalog of the grants a Resource Authorization Server will accept from a Grant Issuer (such as an IdP issuing ID-JAGs): resources, scopes, authorization-details types and claims per target tenant. The discovery side of cross-domain grant redemption — read with `draft-ietf-oauth-identity-assertion-authz-grant` and `draft-carleton-workload-authz-grant`."),
 ("mcguinness-oauth-cimd-sw-stmt", "Take-in-full (McGuinness), found by person-id enumeration. Lets a trusted reviewer vouch for the exact octets of a client's Client ID Metadata Document, so an AS can admit the client on that review without registration. Client trust rather than delegated authority — tracked because the author's body of work is taken in full. Companions: `-registration` and `-lifecycle` (both added this sweep). Explained in the Control Plane post 'CIMD Anchors the Client. A Software Statement Vouches for It.' (6 Nov 2026, Industry tab). Builds on `draft-ietf-oauth-client-id-metadata-document`."),
 ("mcguinness-oauth-cimd-sw-stmt-registration", "Take-in-full (McGuinness). Dynamic Client Registration (RFC 7591) driven by a CIMD software statement: every registered metadata value comes from the reviewed document, not the request. Companion to `draft-mcguinness-oauth-cimd-sw-stmt`."),
 ("mcguinness-oauth-cimd-sw-stmt-lifecycle", "Take-in-full (McGuinness). Withdrawal, supersession and replacement of a CIMD software statement after an AS has admitted or registered a client on it — the revocation half of the pair. Companion to `draft-mcguinness-oauth-cimd-sw-stmt`."),
 ("schrock-oauth-exact-action-identifiers", "Take-in-full (Schrock, person 163567). Carries the Canonical Action Identifier (`draft-schrock-canonical-action-identifier`) into OAuth RAR as an `action_id` member that a resource server re-derives and compares before acting, and requests a scheme registry. The canonical-action-identifier tangle (see COLLISION: CAID, `thallapelly-oasnt-caid`, `etcheverry-action-ref`) now has an OAuth carriage."),
 ("wei-schrock-clc-evidence-projection", "Take-in-full (Schrock co-author, found by person id — invisible to a `schrock-` prefix query). Projects native authorization evidence into the evidence view of `draft-wei-capability-language-core` and binds the EMILIA evidence chain; adds no authorization model of its own."),
 ("ashcroft-approval-record", "Take-in-full: co-authored by Blake Morrison (person 161913), found only by person-id enumeration. Defines evidence of *how* a standing grant was approved, bound to the exact issuance and carried to a verifier days later — the acr/amr analogue for approval ceremonies. Directly on-subject; discussed on the Web Bot Auth list."),
 ("morrison-command-authority-long-delay", "Take-in-full (Morrison). Profiles the Command Authority Envelope of `draft-morrison-ot-command-authority` for enforcement points out of contact for seconds to weeks: how two implementations agree, from signed revocation status and a monotonic counter, when revocation should be assumed."),
 ("morrison-cross-handle-compute-lease", "Take-in-full (Morrison). A bounded, revocable, turn-metered lease by which one `~handle` principal runs a task on another principal's machine without opening an inbound path — delegation of compute between identities."),
 ("morrison-cross-surface-canonical-knowledge", "Take-in-full (Morrison). **Peripheral:** integrity between the human-rendered and agent-read versions of the same knowledge artefact (anti-cloaking). Tracked only under the take-in-full rule."),
 ("morrison-identity-streams", "Take-in-full (Morrison). **Peripheral:** a per-trait source tag so a receiver can apply consent and lawful-basis limits to inferred identity claims."),
 ("morrison-org-alter-threshold-signing", "Take-in-full (Morrison). FROST (RFC 9591) threshold custody for an organisational identity's signing key — a quorum of members signs for the organisation. Key management, peripheral to delegation."),
 ("morrison-outcome-attestation", "Take-in-full (Morrison). Zero-knowledge attestation that an interaction outcome occurred against a consented target without disclosing method or input."),
 ("morrison-relay-storage-authorisation", "Take-in-full (Morrison). **Peripheral:** signed storage allowances on deep-space relays, answering a requirement in the IP-in-deep-space use-case work. With `morrison-tiptop-disconnected-trust`, the family's first drafts aimed outside agent systems."),
 ("morrison-signed-policy-conferral", "Take-in-full (Morrison). **Peripheral:** quorum-signed distribution of a defensive policy with an exclusion proof and staged rollout."),
 ("morrison-substrate-wake", "Take-in-full (Morrison). **Peripheral:** re-entering a suspended agent session on message arrival without making it network-addressable."),
 ("morrison-tiptop-disconnected-trust", "Take-in-full (Morrison). Defines the disconnected trust model the IP-in-deep-space architecture names but leaves unspecified: every trust decision from held data with a declared maximum age. Relevant to offline verification of delegated authority generally."),
 ("morrison-venue-log", "Take-in-full (Morrison). A signed public log for list posts in which a post an agent wrote names the agent, the person it acts for and how much that person reviewed it — agent attribution applied to mailing lists."),
 ("sharif-mars-rating", "Take-in-full (Sharif, person 161179) — the author's 16th tracked draft. **Peripheral:** a 0–5 rating of resistance to an autonomous AI adversary, not a delegation mechanism."),
 ("hopley-x402-settlement-anchoring", "Take-in-full (Hopley x402 family). Chain-agnostic anchoring of the family's canonical settlement reference so a settlement can be verified offline from transaction bytes."),
 ("hopley-x402-atb-reputation-credential", "Take-in-full (Hopley x402 family). A post-quantum-signed reputation credential presented to x402 gateways for reputation-gated pricing — the family's first credential about the *agent* rather than the payment."),
 ("kavian-aep-service-documents", "Take-in-full (Kavian AEP family). **Peripheral:** discovering and acknowledging service documents during agent enrollment."),
]

# ---- new drafts: general sweep, alphabetical ----
GEN = {
 "agentir-aepp": "Agentic payments (in scope since 11 Aug 2026). Adds an execution-and-payment layer over the agent://, mcp://, ANS and DNS-AID naming schemes, with on-chain payment verification and receipts. Earlier revisions were never tracked.",
 "b-external-admission-boundary": "Separates evidence of a decision from *authority separation*: execution may proceed only on an allow decision issued outside the executor's trust domain, which a signed pre-execution record alone does not prove.",
 "bates-atp": "Signed-causality DAG for agent transactions. **COLLISION — \"ATP\" is now three:** Lewis's `atp-core` (Industry tab), `draft-sharif-agent-transport-protocol` (Agent Transport Protocol) and this Agent Transaction Protocol — always name the full slug. Ships its own test-vector draft.",
 "bates-atp-test-vectors": "Golden vectors (JCS canonicalization, nodeId, Ed25519) for `draft-bates-atp`, tracked under the maintainer's interest in interop test vectors.",
 "cea-list-vaultys-oauth-agent-deleg-reqs-gaps": "CEA-List and Vaultys. A requirements and gap analysis of OAuth's single-principal, single-hop delegation model against multi-hop agent delegation — the same genre as `draft-chen-oauth-agent-authz-use-cases`, which Justin Richer argued at IETF 127 should not be adopted as a use-case document.",
 "chandra-wimse-partition-tolerant-renewal": "Same author as `draft-chandra-agent-registry-corroboration`. What a workload does when its issuer is unreachable: extend-only renewal attested by a pre-appointed threshold of peers. The partition case every short-lived-credential design assumes away.",
 "chuang-agent-attribution-header-fields": "Email header fields naming the humans responsible for an agent sender — attribution in mail rather than HTTP. The DISPATCH list carried a 27-message thread on an `Agent-of` email header in the same window.",
 "correa-agent-capability-binding": "Composes AAT (`draft-niyikiza-oauth-attenuating-agent-tokens`) with a replayable action record into an enforcement profile with argument constraints, taint propagation and consent binding; offered to the AUDIT list as an implemented receipt plus transparency log.",
 "cosme-audit-agent-traceability": "Written for the AUDIT effort: requirements and an evidence model for delegation and interaction traceability (user → agent → sub-agent → tool), built on a hash-chained exhibit registry.",
 "craig-oauth-rar-payment-mandates": "Two RAR authorization-details types for agent payment mandates plus approval reasons and receipts — what banks need that RFC 9396 does not say. Announced on the OAuth list. Read with `draft-martinez-itp-agent-mandates` and the AP2 mandate model.",
 "curtis-agentproto-cross-owner-usecases": "AGENTPROTO use-case input that states delegation constraints as dialog-protocol requirements: a spending limit that travels with the work, a cap on re-delegation depth, ownership, disclosure and retention.",
 "das-cross-device-authority-revocation": "Picked on merit from the `das-` volume filer: revoking an agent does not stop a copy of it running on another device. Part 10 of a twelve-part 'Secure AI Execution-Finality' series filed 27 Oct; the other eleven parts are not tracked.",
 "das-protected-transaction-authority": "Picked on merit from the `das-` volume filer (now 8 tracked of more than 100): the clearest statement of the series' argument — a valid credential is not authorization for the exact effect — applied to delegated operations, with non-bearer authorization.",
 "decisium-authorization-disposition": "A sibling object to check results that records a human authorization still outstanding — a condition claim-state receipts cannot express. Sent to DISPATCH for guidance.",
 "durga-agent-clear-revocation": "Picked on merit (Durga is a volume filer; 3 tracked). Transitive revocation across a delegation DAG, the gap RFC 7009 leaves. Read with `draft-nandakumar-oauth-delegation-revocation` and `draft-watts-oauth-agent-revocation-closure`.",
 "durga-pquip-pqc-agentic-delegation": "Picked on merit: post-quantum hybrid delegation chains and Merkle-aggregated receipts. With `draft-uppalapati-wimse-pq-agent-identity` and `draft-burls-mtac`, the PQ corner of agent delegation.",
 "gaikwad-scim-mcp-server": "SCIM resource types that carry an organisation's decisions about MCP servers — approval, accountable owner, permitted users, withdrawal — to gateways and registries from other vendors. Identity governance for agent tooling.",
 "ganesan-agent-authenticator": "Passkey-like, hardware- and origin-bound authentication for agents, with explicit human approval of each agent and of high-risk actions.",
 "gilda-audit-restoration-evidence": "Same author as `draft-gilda-audit-agent-audit-record`; posted to the AUDIT list. Records for the authority lifecycle after an incident — incident action authorization, revocation sweep, re-enable decision — a stage (re-authorization) few drafts cover.",
 "gruszka-audit-decision-receipts": "Already at -12; first tracked. Maps a decision receipt and an outcome receipt onto the Interaction, Action and Authorization Transition Records of `draft-kuehlewind-audit-architecture`. The author's three evaluation-receipt drafts are not tracked — evaluation evidence, not authority.",
 "gunuganti-agent-approval-evidence": "Targets PAP (Personal Agent Protocol), whose approval is the agent's own statement: replaces it with sealed evidence that the owner approved the spend. The same PAP gap McGuinness's Mission-extension posts address.",
 "gupta-mih-maprg-nfc-agent-evidence": "Co-authored by Steven Mih (the tracked `mih-` author). Layered evidence from an NFC tap through to an agent payment record.",
 "hamlett-selo-architecture": "Negotiated, signed access agreements between organisations' agents in place of pairwise connectors and long-lived shared credentials. Requested DISPATCH guidance; IETF 127 side meeting.",
 "he-agentproto-verifier-evidence": "Verifier side: whether a check was ever exercised into its rejecting and indeterminate branches. The second verifier-side draft in the corpus, after `draft-jackson-wimse-evaluation`.",
 "liu-agent-action-confirmation": "Human confirmation of side-effecting agent actions, outside LLM inference, that a receiving agent in a delegation chain can verify.",
 "liu-audit-enforcement-points": "Agent, Gateway and Host enforcement points and what each can observe for audit; posted to the AUDIT list.",
 "liu-oauth-delegation-chaining": "Fills what ID-JAG leaves to profiles — actor_token validation, policy and the issued `act` claim — for multi-hop chains. Competes directly with `draft-mcguinness-oauth-actor-profile` and `draft-mw-oauth-actor-chain`.",
 "liu-oauth-scenario-discovery-authz": "Couples service discovery with authorization for applications an agent has no prior relationship with, obtaining a delegated session without handling the user's primary credentials.",
 "malhotra-scitt-oar": "A SCITT profile admitted under the agent-authority exception (like `draft-lemonnier-scitt-decision-provenance`): were the relied-on authorizations valid at commit, did a named person approve this exact action, and did the system of record change as recorded.",
 "manyfolks-agentproto-arch": "Rosenberg, Sarker, Reddy, Yao, Liu and Krishnan — chairs and leading proponents. A candidate for the AGENTPROTO charter's informational-architecture milestone (adopt by Feb 2027); an 18-message list thread.",
 "mckenna-webbotauth-collection-attestation": "Builds on `draft-rescorla-anonymous-webbotauth`: attested conduct for anonymous web data collectors. The author argued on the AUDIT list that the same anonymity bar should apply to audit correlation.",
 "miao-wimse-http-signature-test-vectors": "Interop vectors (6 positive, 23 negative, each tied to a normative requirement) for `draft-ietf-wimse-http-signature` — tracked under the maintainer's interest in test vectors.",
 "miller-ztip": "Three primitives — verifiable delegation, intent binding, behavioural attestation — for multi-agent systems. A companion negotiation draft (`miller-ztnp`) is not tracked.",
 "molas-agent-principal-refs": "A comparative evaluation, not a mechanism: how in-progress specs reference the principal behind an agent — who learns the identity, linkability, who can resolve it, how fast a withdrawn principal stops being accepted. 17-message WIMSE thread. Read with `draft-hulea-wimse-agent-mandate` and `draft-le-agent-passport`.",
 "mozleywilliams-dawn-dnsaid": "DNS-AID, now filed under the newly chartered DAWN WG's name (replaces `mozleywilliams-dnsop-dnsaid`, untracked). Infoblox, Amazon, GoDaddy and Deutsche Telekom authors. One more use of the letters A-I-D — see COLLISION.",
 "nandakumar-agentproto-pace-authz": "Picked on merit from `nandakumar-` (volume filer). Delegation and single-action approval inside PACE dialogs, reusing OAuth and WIMSE. **Name collision — \"PACE\":** also used by Meunier's Web Bot Auth `meunier-webbotauth-capacity-management` (\"PACE: Capability Management for Agents\", untracked).",
 "nandakumar-oauth-actor-bound-token-exchange": "Picked on merit: token exchange in which the issued token is bound to the named actor's key rather than the requester's — an orchestrator obtains a token for the agent that will act.",
 "nandakumar-oauth-delegation-revocation": "Picked on merit: security events that tell downstream delegatees a delegation was revoked — push, where status lists and introspection only answer a verifier that asks.",
 "nandakumar-wimse-delegator-bound-chains": "Picked on merit: requires each child token in an attenuated chain to be signed by the key its parent confirms, so every hop provably granted the next. Addresses a gap in AAT and `draft-asor-wimse-agent-delegation-chain` raised in the cross-draft reconciliation threads.",
 "nandakumar-wimse-wpt-message-binding": "Picked on merit: extends WPT binding to non-HTTP messages (pub/sub, WebSocket) through TLS-terminating intermediaries.",
 "nassar-agentproto-trail": "Agents keep acting only while their overseers can reach them: an edge outside the sandbox signs each call as a COSE Action Record into a tamper-evident log, revocable by parties other than the operator. Several AGENTPROTO threads.",
 "newton-agreement-evidence": "A countersigned agreement attestation among negotiating agents — the commitment artifact between principals that offers and signatures alone do not produce.",
 "noss-jeftovic-groundmark-core": "Replaces `noss-jeftovic-groundmark-attestation` (untracked). DNSSEC-anchored agent keys plus HTTP Message Signatures — a DNS-anchored alternative to Web Bot Auth's key directory, like the `ferro-*` ApertoID pair.",
 "oga-musubi-settlement": "Deterministic recomputation of whether recorded agent acts stayed within a signed two-party grant, anchored to Bitcoin headers; AGENTPROTO use-case input.",
 "ovalles-ai-terms": "Per-use terms, prices and receipts published at /.well-known/ai-terms and written as AIPREF vocabulary statements — agentic payments meeting AIPREF.",
 "pandey-agent-identity": "Per-tool-call, session-scoped authorization for agents on WIMSE and OAuth, replacing shared service accounts.",
 "peterson-stir-agentic": "Jon Peterson extends STIR to agents placing calls for users and enterprises — agent identity reaching the telephone network.",
 "radusch-oauth-subject-proof": "A third kind of introspection/revocation caller: a client acting for the user that ends a grant the user gave a *different* client — disconnecting an AI agent. Author active in the Actor Profile adoption thread.",
 "rampertab-audit-agent-authority-history": "An append-only signed history of grants, admissions and refusals, so an audit can show what an agent was allowed to do when it acted. 22-message AUDIT thread.",
 "rosario-http6-authority-continuity": "Part of a three-draft \"HTTP6\" set filed together: carries which authority survives delegation across organisations, from an admission receipt for the human decision to the resource commitment.",
 "rosario-http6-problem-statement": "Problem statement for the three-draft \"HTTP6\" set: hereditary authorization across workload generations and administrative boundaries.",
 "rosario-http6-w1-profile": "The HTTPS binding of the \"HTTP6\" set: signed approval and delegation records, a time-bounded execution permit reserving a shared allowance.",
 "saurabh-asp-framework": "Clearinghouse-issued authorization with budget-limited recursive delegation across domains — spend ceilings as a delegation constraint, cf. `draft-hardt-aauth-budgets`.",
 "sogomonian-aiid": "Same author as the tracked `draft-sogomonian-aiip-core` and `draft-sogomonian-aiip-aiid` (AIP COLLISION). A standalone AIID: a durable agent identifier plus a runtime control status an owner can set and a relying party checks just before acting — revocation as a kill switch.",
 "stafordtituss-agentic-mandate-evidence": "A deterministic three-valued evaluation (preserved / violated / unresolved) of whether execution stayed within delegated authority, over AUDIT-architecture records.",
 "sweeney-oauth-brokered-authorization": "Same author as `draft-sweeney-wimse-credential-delegation`. Grant custody across short-lived client instances, so a user's authorization outlives the instance that obtained it — the instance problem McGuinness's 'Client Instances Aren't Actors Either' takes up from the other side.",
 "vilgalys-webbotauth-signed-agent-metadata": "Per-tenant metadata under a multi-tenant platform's shared Web Bot Auth key. At IETF 127 the WBA chairs placed sub-agent and session-level identification of this kind outside the current charter.",
 "watts-sink-attested-closure": "Picked on merit (Watts stays pick-on-merit; now 14 tracked): the evidence format for `draft-watts-oauth-agent-revocation-closure` — revocation is closed only when every sink acknowledges the cut.",
 "williams-oauth-poi-chained-state": "Extension to `draft-williams-oauth-poi-core`: multi-party escalation, asynchronous review and concurrency for HITL approvals.",
 "williams-oauth-poi-core": "Paul Williams — **not** the Jeffrey Williams of `draft-williams-intent-token`. Resource-server-signed challenges binding exact canonical parameters to human-readable facts for HITL step-up. Belongs beside the Intent Token tangle (see COLLISION) and `draft-rosomakho-oauth-txn-challenge`.",
 "wright-verdict-record": "An auditor's result as a checkable record citing receipts by digest. Requested a DISPATCH slot and held an AUDIT side meeting at IETF 127.",
 "xg-payment-dispute-profile": "Agent-initiated payment disputes: a signed dispute receipt linking the decision to card-scheme evidence categories and the agent's delegated scope. A SCITT payload, admitted because it concerns agent payment authority.",
 "yossif-psea": "-03, Oct 2026; missed by the 28 Oct sweep, found from the OAuth list. An EAT profile for what-you-sign-is-what-you-execute evidence that a present, verified human approved the action.",
 "yu-agent-identifier-rdap": "RDAP query profile for agent identifier registration data including revocation status — pairs with Drake's `draft-drake-agent-identity-resolution`.",
 "zagarella-verified-human-root": "-01, 23 Aug 2026 — missed by three sweeps, found from the OAuth/WIMSE lists. Same author as `draft-zagarella-autonomy-governor`. A verified, live human at the head of a delegation chain and behind audit records.",
 "zambo-aer1-attribution-profile": "Fourth tracked Zambo draft. Adds optional maker attestation to `draft-zambo-aer1`, whose receipts deliberately carry no issuer authentication.",
 "zehavi-oauth-aud-bound-authz": "Same author as `draft-zehavi-oauth-authz-req-del-chain`. Presented at IETF 127 as audience-bound token exchange: preserve the original token and its delegation chain when a protected resource exchanges it. McGuinness suggested JAGs; Parecki pointed to `draft-mcguinness-oauth-id-continuation-assertion`.",
 "zeng-osap-capability-tokens": "Attenuation-only capability tokens for delegation between agents on one local system; pairs with `draft-zeng-osap-consent-receipts`.",
 "zeng-osap-consent-receipts": "Offline-verifiable consent receipts binding a user's decision to a task, agent, audience and action set; pairs with `draft-zeng-osap-capability-tokens`.",
 "zhang-audit-record-limits": "The corrective, in the manner of `draft-sergeev-claim-boundaries`: what signing, chaining, countersigning and transparency registration do and do not establish about an agent audit record.",
 "zly-aibsn-agent-status": "A public registry (running since Sep 2025) of agent codes with active/revoked status, plus a described commercial offering. Status lookup as revocation.",
}

# ---- governance notes appended to existing rows (slug -> text) ----
GOVNOTE = {
 "draft-mcguinness-oauth-actor-profile": "**30 Nov 2026 (IETF 127):** presented at the joint OAuth/WIMSE session (19 Nov). Ray and Arndt Schwenkschuster supported adoption and the chairs took a sense of the room; Justin Richer asked whether OAuth is the right forum and how to start simply, and the minutes record it as reasonable to seek clarification before an adoption call. On the list the `draft-mw-oauth-actor-chain` authors proposed their declared-full profile as the starting text instead; Kasselman, Campbell and Niyikiza favoured a narrow first document with provenance and selective disclosure as follow-on profiles, and Radusch and Aizenman asked for a stable grant-level identifier. Now -02 (26 Nov). **No adoption call yet.**",
 "draft-mw-oauth-actor-chain": "**30 Nov 2026:** after IETF 127 the authors proposed its declared-full profile as the starting text for shared JWT access-token delegation rules, against `draft-mcguinness-oauth-actor-profile`, and offered to split declared-full into a short core with the other five profiles in their own documents.",
 "draft-carleton-workload-authz-grant": "**30 Nov 2026: WIMSE call for adoption opened, closing 21 Dec 2026** (chairs Richer and Kasselman), after the Oct interim and an IETF 127 presentation. First replies favour adoption (Lombardo/AWS, Moore/FusionAuth, Schwenkschuster/Defakto). At the joint session Richer proposed a taxonomy — ID-JAG for a person, WAG for a workload, a 'TAG' for a transaction in progress — with WAG and TAG layered. Resolves the 28 Oct EoI watch item.",
 "draft-fletcher-oauth-txn-token-chaining-profile": "**30 Nov 2026 (IETF 127):** presented at the joint OAuth/WIMSE session. Open questions: sender constraining and subject mapping. Max Gerber asked why a new JAG type is needed beside ID-JAG and WAG; Richer's ID-JAG / WAG / TAG taxonomy places this as the transaction-scoped member; Campbell felt too much leaks into the JAG. Broad agreement that it fills a real gap.",
 "draft-ietf-oauth-identity-chaining": "**30 Nov 2026:** now -17 (12 Nov 2026), still in the RFC Editor queue and still *blocked*. Presented at IETF 127 as an RFC-to-be; no RFC published yet.",
 "draft-ietf-wimse-workload-identity-practices": "**30 Nov 2026:** IETF Last Call closed 13 Nov; now -09 (23 Nov 2026), IESG state **Waiting for AD Go-Ahead**.",
 "draft-ietf-wimse-http-signature": "**30 Nov 2026:** now -09 (20 Nov 2026), in **AD Evaluation**. `draft-miao-wimse-http-signature-test-vectors` (added this sweep) publishes 29 vectors against it.",
 "draft-ietf-wimse-workload-creds": "**30 Nov 2026:** the chairs ran an IPR poll on the list (17 Nov); authors report none — the usual step before WG Last Call.",
 "bofreq-kuhlewind-audit-agent-use-of-delegation-and-interaction-traceability": "**30 Nov 2026 — BoF outcome (IETF 127, 17 Nov): no WG for now.** AD Chris Inacio said the scope needs much more refinement and cannot progress as defined; the charter goes back to the proponents for a **second BoF**. Polls: problem understood 52 yes / 80 no; IETF the right place 113 / 28; scope correct 33 / 117; deliverables correct 32 / 92; form a WG 60 / 85; willing to work on it 91 / 44. Large deployers at the mic (Cloudflare, Google, Meta, Cisco) were red or yellow, and Nottingham, Hardie and Rescorla raised pervasive-monitoring objections (RFC 7258). The list was closed until 3 Dec 2026.",
 "draft-kuehlewind-audit-architecture": "**30 Nov 2026:** the AUDIT BoF at IETF 127 did not produce a WG; a second BoF is expected (see the bofreq row). The HUB still has no venue.",
 "draft-rosenberg-oauth-aauth": "**30 Nov 2026 (IETF 127):** presented in OAuth (18 Nov). Parecki called it a profile of OAuth building blocks useful beyond agents; McGuinness pointed to `draft-rosomakho-oauth-txn-challenge` and DTR and said Mission covers more; Lombardo asked for coordination with Mission. No adoption request recorded.",
 "draft-rosomakho-oauth-txn-challenge": "**30 Nov 2026 (IETF 127):** presented in OAuth (20 Nov). Nick Watson and Aaron Parecki said it is useful for non-agentic cases too and want it published so the headers can be reused; Rosenberg called it very similar to his aauth.",
 "draft-liu-mcguinness-oauth-bounded-work": "**30 Nov 2026 (IETF 127):** presented in OAuth. Richer: the WG must address the problem but he is not convinced by any proposal, and attenuation may be incomputable; the chairs asked to discuss the problem first; McGuinness proposed a use-case interim.",
 "draft-mcguinness-oauth-client-instance-id": "**30 Nov 2026:** presented at IETF 127 with `client-attesters` (20 Nov); Richer said he would support the work in the WG; Tschofenig flagged terminology clashes with RATS.",
 "draft-mcguinness-oauth-client-attesters": "**30 Nov 2026 (IETF 127):** presented with `client-instance-id`; Richer supportive; Tschofenig asked to align 'attest', 'verifier' and 'endorse' with RATS usage.",
 "draft-chen-oauth-agent-authz-use-cases": "**30 Nov 2026 (IETF 127):** presented; Richer recommended against adopting use-case documents generally, Zehavi supported this one.",
 "draft-chen-oauth-agent-intent-token": "**30 Nov 2026 (IETF 127):** presented; Zehavi objected to the AS interpreting unstructured intent (prompt-injection risk); McGuinness noted overlap with Mission. Chairs: interims are coming.",
 "draft-skyfire-oauth-kyapay-token": "**30 Nov 2026 (IETF 127):** presented by Mike Jones; four reviewers volunteered. Christopher Patton (Cloudflare) called it a privacy problem enabling cross-site correlation; Tschofenig said payments are in charter and the AMR piece is low-hanging fruit.",
 "draft-tulshi-oauth-transactional-access-tokens": "**30 Nov 2026 (IETF 127):** presented at the joint session; Fletcher saw no need to standardize, Tulshibagwale disagreed; moved to the list.",
 "draft-ietf-wimse-aims": "**30 Nov 2026 (IETF 127):** Campbell presented AIMS as composing existing standards into a deployable framework and moving it toward a more advisory document.",
 "draft-zehavi-oauth-authority-metadata": "**30 Nov 2026 (IETF 127):** presented; Lombardo and Schwenkschuster felt it overshoots, and Richer suggested returning pointers rather than large metadata blobs.",
 "draft-ietf-webbotauth-httpsig-protocol": "**30 Nov 2026 (IETF 127):** the chairs re-confirmed that sub-agent, session-level and end-user tracking (Signed-Agent-Metadata, PACE) is out of scope for the current charter, and IP-range publishing (SAIL) is outside it too.",
 "draft-hawkins-scitt-attested-agent-payment": "**30 Nov 2026:** the latest revision is retitled **'Notice of Discontinuation: Attested Agent Payment'** — the author has withdrawn the design. Kept, like an expired draft, as evidence of what was proposed.",
 "draft-kanojia-creduent-agent-uri": "**30 Nov 2026:** the scheme was renamed from `agent:` to **`creduent:`**, so the `agent:` URI COLLISION recorded on 28 Oct (with `narvaneni-agent-uri`) is resolved on this side.",
 "draft-ietf-agentproto-usecases-requirements": None,
}

# rows whose title change is substantive -> also replace summary from current abstract
SUBSTANTIVE = """mw-oauth-actor-chain mcguinness-oauth-client-instance-id mishra-oauth-agent-grants zhu-oauth-async-delegation
das-execution-finality-ai-interoperability morrison-identity-pronouns morrison-solo-agent-earn-registration
morrison-compute-location-gate morrison-live-reference-resolution morrison-claim-currency schrock-ep-presentation-binding
singh-psi-agent singh-psi laxsharma-pact kanojia-creduent-agent-uri watts-oauth-agent-revocation-closure rampalli-pedigree
cui-dawn-mdi-model kay-dawn-use-cases drake-agent-identity-registry wang-dmsc-drisac mcphillips-agentenvelope-derived-authority
burls-mtac chueayen-attestation-receipts lee-orprg-permit-receipts morrison-ot-command-authority
schrock-ep-authorization-evidence-chain kroehl-agentic-trust-aae pidlisnyi-aps emerson-oauth-user-mediated-delivery""".split()
# title-only refresh
TITLE_ONLY = """farrel-dawn-terminology moussa-dawn-gap-analysis sharma-oauth-identity-propagation-context ietf-oauth-security-topics-update
kuehlewind-audit-architecture singla-agent-identity-protocol prakash-aip aip-agent-identity-protocol fletcher-oauth-txn-token-chaining-profile
sharif-agent-transport-protocol sharif-agent-audit-trail aiendpoint-ai-discovery rosenberg-aiproto-cheq oauth-ai-agents-on-behalf-of-user
reece-wimse-cross-org-delegation munoz-wimse-authorization-evidence winmagic-wimse-condition-bounded-credentials yang-dmsc-ioa-task-protocol
somoza-dmsc-atn-agent-trust-negotiation chen-oauth-agent-authz-use-cases chen-oauth-roadmap das-agentic-execution-finality
watts-fic-continuity hawkins-scitt-attested-agent-payment""".split()

INDUSTRY_KARL = [
 ("McGuinness — Client Instances Aren't Actors Either", "https://notes.karlmcguinness.com/notes/client-instances-arent-actors-either/", "6 Nov 2026",
  "Revisits his May argument: an instance is not a new client, but nor is it an actor merely by being an instance — one harness can host an agent and its sub-agents, and an agent can move between machines. The instance belongs beside the actor chain; the client endorses which attesters may speak for its instances, and the AS authenticates an instance from a trusted attestation plus proof of the attested key.",
  "The explainer for `draft-mcguinness-oauth-client-instance-id` and `draft-mcguinness-oauth-client-attesters`, both presented at IETF 127."),
 ("McGuinness — CIMD Anchors the Client. A Software Statement Vouches for It.", "https://notes.karlmcguinness.com/notes/cimd-software-statements-two-anchors/", "6 Nov 2026",
  "An enterprise approves an application and then repeats that approval in every provider's console. CIMD gives providers a common client identifier and metadata source but not a common review decision. A CIMD software statement binds a trusted issuer's review to the exact bytes of the client's document, so providers that accept the reviewer can admit on one review while keeping their own authorization decision.",
  "The explainer for the three `draft-mcguinness-oauth-cimd-sw-stmt*` drafts added this sweep."),
 ("McGuinness — Super-Agents Need Missions", "https://notes.karlmcguinness.com/notes/super-agents-need-missions/", "6 Nov 2026",
  "Reads DeepSeek's 'Exploring Super-agent Design' — an always-on agent whose prototype gives each piece of work a Ticket and a Mandate the host enforces — and follows one bug-fix through report, patch, pull request and merge request, showing where shared accounts, prompt-level limits and unrevocable in-flight work fall short, and what a Mission changes at each step once work reaches systems the operator does not run.",
  "Mission-Bound Authorization applied to a third-party agent architecture."),
 ("McGuinness — An Agent Is Not Its OAuth Client", "https://notes.karlmcguinness.com/notes/an-agent-is-not-its-oauth-client/", "11 Nov 2026",
  "Thirty agents behind one platform client look like one caller; a client per agent loses its restrictions when the agent moves. Proposes Agent Principal Profiles: the enterprise IdP resolves execution evidence to an Agent Principal, authorizes each client's use of it separately, and names it as the actor of an ID-JAG or the subject of a Workload Authorization Grant when it acts alone.",
  "**Agent Principal Profiles is not yet on Datatracker** (checked 30 Nov 2026) — added to the pending watch list, not as a placeholder row. Bridges ID-JAG and `draft-carleton-workload-authz-grant`, whose WIMSE adoption call opened the same month."),
 ("McGuinness — The Mission Extension for PAP 1.0", "https://notes.karlmcguinness.com/notes/the-mission-extension-for-pap/", "14 Nov 2026",
  "The Mission extension for PAP 1.0 in one place: no change to PAP core for anyone who does not use it, the poppy.json entry, pushed sign-in with authority entries and consent text, the read and actions-service tokens, the check a company runs on each agent approval, refusals, retries, how a Mission ends, twenty-three conformance tests, and a comparison with task grants, backchannel approval, signed mandates and payments.",
  "Consolidates the Oct PAP posts into a specification-shaped reference. Read with `draft-gunuganti-agent-approval-evidence` (added this sweep), which attacks the same PAP approval gap."),
]
INDUSTRY_FLANAGAN = [
 ("Flanagan — When AI Agents Use the Web, What Counts as Success?", "https://sphericalcowconsulting.com/2026/11/24/when-ai-agents-use-the-web/", "24 Nov 2026",
  "Explores how web performance measurement is changing as AI agents use websites on behalf of users, through the proposed W3C Agentic Web Working Group and WebMCP: the difference between a website operation succeeding and an agent actually fulfilling the user's request.",
  "In scope as the agent slice of her output: it records the **proposed W3C Agentic Web WG** as a venue alongside the IETF's AGENTPROTO and DAWN. Her other three November posts (SPICE at IETF 127, the DC API, agents and accessibility) are out of scope under her filter rule."),
]

SWEEP = "30 Nov 2026"
GOV_HEADING = "30 Nov 2026 sweep: governance (AGENTPROTO + DAWN charters), take-in-full families"
GEN_HEADING = "30 Nov 2026 sweep: general Datatracker sweep + OAuth/WIMSE/AUDIT/AGENTPROTO list pass (alphabetical)"
KARL_HEADING = "30 Nov 2026 sweep: new Control Plane posts (Nov 2026)"
KARL_INSERT_BEFORE = "    # ---- Heather Flanagan / Spherical Cow Consulting"
FLANAGAN_HEADING = "Flanagan — 30 Nov 2026 sweep: one in-scope post of four, Nov 2026"

RENAMES = {
 'draft-agentic-ai-usecases-requirements': ('draft-ietf-agentproto-usecases-requirements', 'IETF (AGENTPROTO WG)',
   "**RENAMED in place 30 Nov 2026 — SUPERSEDES `draft-agentic-ai-usecases-requirements`** (Replaced on Datatracker; successor not previously tracked). **The first AGENTPROTO WG document.** AGENTPROTO was chartered 8 Oct 2026; at IETF 127 (16 Nov) the chairs found rough consensus on the list that this draft was the starting point for use cases and asked for resubmission under WG naming rather than holding a poll. -00 posted 20 Nov 2026; the `replaces` relation and Informational intended status were set on 29 Nov. The charter's milestones: adopt an informational architecture draft by Feb 2027, adopt dialog-management protocol draft(s) by Mar 2027, submit to the IESG by Mar 2028. Previous row text follows. "),
 'draft-birkholz-verifiable-agent-conversations': ('draft-birkholz-vcon-ai-agent-extension', None,
   "**RENAMED in place 30 Nov 2026 — SUPERSEDES `draft-birkholz-verifiable-agent-conversations`** (Replaced on Datatracker; successor not previously tracked). The design moved from a standalone format to an **extension of the vCon (Virtualized Conversation) object**. Birkholz co-authors the HUB `draft-kuehlewind-audit-architecture`, whose curated `composes` edge was retargeted to the new id. Previous row text follows. "),
}

RFC_MOVES = {
 'draft-ietf-oauth-rfc7523bis': ("RFC 10070 — Updates to OAuth 2.0 JSON Web Token (JWT) Client Authentication and Assertion-Based Authorization Grants",
   "https://www.rfc-editor.org/rfc/rfc10070",
   'Published as **RFC 10070**, from draft-ietf-oauth-rfc7523bis -11 (state RFC on Datatracker by 7 Nov 2026; `became_rfc` relation confirmed 30 Nov 2026). **Moved here from the Active IETF Drafts tab on 30 Nov 2026** — the second tracked draft to reach RFC status, after RFC 10017. Updates RFC 7521, 7522, 7523 and 9126 on audience values in client assertions and assertion grants, closing a security vulnerability. Directly relevant to delegation: every JWT-assertion grant in the corpus (ID-JAG, identity chaining, the JAG profiles) inherits these audience rules.'),
}

CHARTERS = [
 ("Charter: AGENTPROTO — Agent Communication Protocols WG (charter-ietf-agentproto-01)",
  "The charter for the AGENTPROTO WG: a common baseline agentic dialog-management protocol — dialog identifiers, lifecycle semantics and propagation of dialog context, with bindings over existing IETF protocols — and a reference architecture integrating related building blocks. Neither replaces application-layer agent protocols nor defines a new transport. Its key considerations name agent identity distinct from user identity (independent revocation, permissions scoped to a subset of the user's, auditability of agent-initiated actions) and delegated authorization across agent dialogs.",
  "https://datatracker.ietf.org/doc/charter-ietf-agentproto/01/",
  "IETF (AGENTPROTO WG charter)",
  "Approved **8 Oct 2026**. **Added 30 Nov 2026 sweep — missed by the 28 Oct sweep**, which checked document queries and the OAuth/WIMSE lists but not group state. Milestones: adopt an informational architecture draft (Feb 2027), adopt proposed-standard dialog-management protocol draft(s) (Mar 2027), submit to the IESG (Mar 2028). First WG document: `draft-ietf-agentproto-usecases-requirements` (-00, 20 Nov 2026); architecture candidate `draft-manyfolks-agentproto-arch`. Chairs include Leslie Daigle; secretary Kehan Yao. **With DAWN, the second agent-specific WG chartered in October 2026** — identity and delegated authorization are named considerations, not deliverables, so the authority mechanisms still belong to OAuth and WIMSE."),
 ("Charter: DAWN — Discovery of Agents With Names WG (charter-ietf-dawn-01)",
  "The charter for the DAWN WG: how a client discovers the minimum public properties of AI resources (type, reachability, communication protocol, services) before selection, invocation or communication — within a local network, within an organisation, and between cooperating parties over the public Internet. Builds on existing protocols and trust models, considering DNS and mDNS; integrity of all discovery information is required. Open-ended search, semantic matchmaking, ranking and intent-based selection are out of scope.",
  "https://datatracker.ietf.org/doc/charter-ietf-dawn/01/",
  "IETF (DAWN WG charter)",
  "Approved **22 Oct 2026** (renamed 24 Aug from 'Discovery of Agents, Workloads, and Named entities'; chairs Dapeng Liu and Frank Brockners). **Added 30 Nov 2026 sweep — missed by the 28 Oct sweep.** Milestones: optional terminology and use-case documents (Jun 2027), protocol specification(s) to the IESG (Dec 2027), architecture (Jan 2028). The discovery corner — the most contested area in the corpus — now has a venue; several tracked `-dawn-` drafts retitled to the new name this window (`farrel-dawn-terminology`, `kay-dawn-use-cases`). Flanagan's 13 Oct post (Industry tab) compares it with the W3C AI Agent Protocol CG."),
]
