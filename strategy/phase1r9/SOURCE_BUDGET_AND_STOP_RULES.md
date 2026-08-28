# Phase 1R9 Source Budget and Stop Rules

**Protocol SHA-256:** `9149A25F15809100CCE1A06CAB8DD6D30BB7E03F9CE74BDB49D04DCFA1FF9D40`  
**Query/source frame SHA-256:** `546FFDB471C50E369BF760A88AE87632FA1AC9196364A92D99DFBD27DE7F7BA1`  
**Status:** `FROZEN DESIGN — ZERO SEARCH IN THIS ROUND`

These are nontransferable ceilings for a separately authorized future intake.
They are not yield targets and do not authorize the work they bound.

## 1. Frozen portfolio ceilings

| Resource | Nontransferable hard ceiling | Zero/replacement semantics |
|---|---:|---|
| Selected domains | exactly 4 frozen strata | no fifth domain; no replacement domain |
| Semantic query batches | exactly 4 per domain: Q1–Q4 | no fifth batch; no batch replacement |
| Semantic query families | the 16 frozen batches in `DOMAIN_QUERY_SOURCE_FRAME.md` | no concept/synonym expansion after freeze |
| Primary full texts opened | at most 8 per domain | unused slots do not transfer; opening is not admission |
| Source leads admitted | at most 3 per domain | zero is legal; no fill pressure |
| Total source leads admitted | at most 10 across all domains | global cap can stop a domain below 3; no reallocation right |
| Closest-theorem field maps | at most 1 per complete future Object | no Object means no field map |
| Source replacement | 0 | inaccessible, nonprimary, invalid, or colliding source is not replaced |
| Cross-domain budget transfer | 0 | unused full-text/lead/query capacity expires in its domain |
| Post-frame scientific amendment | 0 | clerical pre-result syntax repair is not scientific amendment |
| Search in this design round | 0 | no query execution or source opening |
| Solver/proof/experiment in this design round | 0 | no scientific work |

The `PI-BOUNDED-8` profile from the protocol is selected. The cap of eight
permits bounded Q1–Q4 coverage but does not require eight openings. A source
opened once in one domain counts once even if encountered by several batches;
the same source cannot consume another domain's budget unless it independently
instantiates that domain's exact native interface, in which case it counts
separately there. Such cross-domain use grants no budget transfer.

## 2. Accounting rules

1. A full-text slot is charged when the primary/full document is actually
   opened during future authorized execution, whether or not it is admitted.
2. Existing local literature read for frame design is not a Round-9 opening or
   lead. If re-opened during authorized execution, it is charged then and must
   pass the frozen source schema from the start.
3. A bibliographic-index result without opened primary text consumes no
   full-text slot but cannot be admitted. It cannot trigger source replacement.
4. One paper/version identity opened through multiple official mirrors is one
   opening. A materially different version is a second opening and is allowed
   only if the fixed query route reaches it before a stop.
5. Admission occurs only after the 20 source-lead fields and the historical
   screen are complete. An admitted lead still has zero scientific credit.
6. The per-domain three-lead cap and total ten-lead cap apply simultaneously;
   the earliest cap controls.
7. A future Object can map at most one closest theorem. No unused map transfers
   to another Object or domain.
8. Query-engine syntax changes must be logged as meaning-preserving repairs.
   A new semantic token, synonym class, concept, venue, date, or route is a
   prohibited material amendment.

## 3. Earliest-event domain stop rule

For each domain, stop future Pass 1 immediately at the first applicable event:

1. the domain's primary-full-text cap of 8 is reached;
2. three source leads are admitted for the domain;
3. the portfolio total of 10 admitted leads is reached;
4. direct exact historical identity occupies every otherwise valid lead reached
   by the frozen batches;
5. every otherwise valid lead requires hidden or non-native access;
6. required primary text is inaccessible and the affected frozen route has no
   legal authoritative version; source replacement remains zero;
7. an authority, date, query-semantic, historical, source-hierarchy, or budget
   barrier is breached;
8. all four Q1–Q4 batches and their fixed strings/routes are complete; or
9. the parent Phase 1R9 execution authority is absent, paused, or revoked.

The recorded stop is narrow. It does not mean the domain lacks an open problem,
theorem, useful source, or future value.

## 4. Batch completion and inter-batch order

Future execution order is `D01` through `D04`; within a domain it is Q1, Q2,
Q3, Q4. These are administrative orders, not rankings. A domain-level stop
prevents later batches in that domain and creates no right to transfer their
capacity.

A batch completes when every exact semantic string has been attempted through
its frozen route set, unless an earlier domain stop fires. Completion with zero
admitted leads is legal and uses the exact non-hit label in the query frame.
Search failure, index outage, solver failure, timeout, and unavailable text are
not scientific evidence.

## 5. Direct-collision stop semantics

“Exact historical identity occupies all valid leads” requires a field-level
identity certificate for every otherwise admissible lead reached before the
stop. One collision cannot close a broad domain. An adjacent warning cannot
fire this stop. A process/inactive family can prevent exact-lineage revival but
cannot be reported as proposition falsity or domain exhaustion.

If even one reached lead remains materially different and passes native access,
the identity-all-leads stop is unavailable; the process continues only within
the remaining original cap and strings. No replacement query is generated.

## 6. Inaccessible-source semantics

The future executor may use only the hierarchy frozen in the query frame. If no
permitted primary/full version is accessible, the record is not admitted and
no factual content is inferred. The missing document is not replaced by a new
source, a survey, a snippet, a later date, or an expanded synonym. If this
removes the last legal route for the domain, the domain stops with the exact
inaccessible-source label.

## 7. Zero-result and null semantics

Zero admitted leads in one or all domains is a valid Pass-1 outcome. Zero may
later propagate to zero Object Cards, descriptors, children, eligibility
candidates, and a null portfolio. It cannot cause a fifth domain, replacement
source, transferred budget, altered date, relaxed history gate, or expanded
query.

The null option remains available at every future allocation gate. This frame
does not predict or require any survivor.

## 8. Breach rule

Any search before explicit PI execution authority, any creation of
`literature/round9/` in this design round, or any post-result semantic/budget
change is an authority breach. Stop immediately, preserve existing bytes, and
request PI direction. A breach is process evidence only and cannot be converted
into a scientific result.
