# Phase 1R9 Downstream Budget and Order

**Status:** `FROZEN — BEFORE PASS 1 SEARCH`  
**Freeze time:** `2026-08-10T12:44:57.8831115+08:00`  
**Observation state:** zero query results, zero external full-text openings, zero Round-9 sources or leads, and zero Object/descriptor/child/eligibility/portfolio artifacts had been observed.

## 1. Pre-search protocol-hash record

The byte-frozen execution protocol existed before the first search result at:

- `strategy/phase1r9/EXECUTION_PROTOCOL.md`;
- SHA-256 `0B0669C956F5437DA8D41B30F44D395510C1748D4A468CCA683649791E2D84E7`.

The exact Object schema also existed before search at:

- `strategy/phase1r9/OBJECT_CARD_SCHEMA.md`;
- SHA-256 `D8968B6DBF92D07FF61EA819347CC1ACB4B1AAB6E5635E9272BDD92D0EC943E6`.

No search result existed when these hashes were recorded. The final decision-log entry will preserve the same hashes after Pass 5, in the PI-required state-update order.

## 2. Barriered state order

| Barrier | Required frozen predecessor | Work allowed after barrier | Forbidden until next barrier |
|---|---|---|---|
| B0 | three pre-search specification files and hashes | Pass 1 only | source-ledger-dependent Objects and all downstream work |
| B1 | search log, source ledger, closest-theorem screen, bibliography hash | one-time Object lead allocation | Object Card content before allocation freeze; any new search forever |
| B2 | `OBJECT_LEAD_ALLOCATION.md` | Pass 2 cards/audits in allocation order | descriptor content |
| B3 | Object ledger and valid-parent freeze manifest | Pass 3A charter and descriptor generation only | any fatal screen or selection |
| B4 | every per-parent batch plus global descriptor-batch freeze manifest | Pass 3B screens and unique selections | descriptor edit, new/fill descriptor |
| B5 | screen/selection registers and tombstones | at most one Pass 3C child per selected parent | selection rerun or runner-up |
| B6 | child ledger and child freeze manifest | Pass 4 eligibility only | probe design/execution |
| B7 | eligibility board/audits | Pass 5 portfolio/null and red team | scientific work beyond intake |
| B8 | portfolio/null and red-team bytes | `DECISION_LOG.md`, then `PROJECT_STATE.md` last | any post-state write |

## 3. Pass-1 nontransferable caps

| Resource | Hard cap/order | Replacement/transfer |
|---|---:|---|
| Domains | exactly frozen `R9-D01`–`R9-D04` in numeric order | no fifth/replacement domain |
| Query batches | exactly 16; Q1–Q4 within each domain | no fifth/replacement batch |
| Semantic strings | exactly 48 already frozen | no new concept or synonym |
| Primary full texts opened | at most 8 per domain | no cross-domain transfer; inaccessible/rejected item not replaced |
| Admitted leads | at most 3 per domain | zero legal; no fill pressure |
| Total admitted leads | at most 10 | global cap stops later admissions; no transfer right |
| Source replacement | 0 | permanent |
| Post-result query/venue/date expansion | 0 | syntax-only meaning-preserving repair must be logged |
| Closest-theorem field maps | at most 1 per complete Object | no transfer |

Full-text accounting begins when an eligible primary/full document is opened. Strict execution order is `D01 -> D02 -> D03 -> D04` and `Q1 -> Q2 -> Q3 -> Q4`. The earliest applicable frozen frame/domain stop controls. A domain stop creates no replacement or budget transfer.

## 4. Pass-2 caps and allocation order

| Resource | Hard cap | Replacement/transfer |
|---|---:|---|
| Complete Object Cards | at most 2 per domain | no third lead after any closure |
| Complete Object Cards phase-wide | at most 6 | no fill after freeze |
| Valid frozen parents | at most 6 | parent replacement 0 |
| Cards per allocated lead | exactly 1 | no source merging or alternate card |
| Separate exactness audits | exactly 1 per attempted card | no repair memo or second audit |

The one-time lead-allocation algorithm is:

1. Freeze all Pass-1 source artifacts and hashes.
2. In round 1, visit D01, D02, D03, D04 and select the lowest admitted Source ID in each nonempty domain.
3. In round 2, visit D01, D02, D03, D04 and select the second-lowest admitted Source ID in each domain where it exists.
4. Stop as soon as six leads have been allocated.
5. Skip absent first/second leads without moving another domain's lead backward or creating a replacement.
6. Do not allocate any third lead.
7. Assign `R9-O01`–`R9-O06` in resulting allocation-row order.
8. Freeze allocation bytes before any Object Card content.

An Object closure does not reopen this algorithm.

## 5. Pass-3 caps

### Per valid parent

| Resource | Hard cap | No-fill/no-replacement semantics |
|---|---:|---|
| Reserved descriptor IDs | exactly 3 | all reserved before content; never recycled |
| Actual descriptor files | 0–3 | unused/generation-failed ID has no fill right |
| Fields per descriptor | exactly 24 | no appendix/extra scientific field |
| Words per descriptor | at most 2,000 | unused words do not transfer |
| Frozen source loci per descriptor | at most 4 | no new search; no transfer |
| Generation time | at most 20 minutes/reserved ID and 60 minutes/parent | timeout is a generation stop, not evidence |
| Selected children | at most 1 | replacement 0; runner-up 0 |
| Eligibility audits | at most 1 | type-shopping/second audit 0 |

### Phase-wide

| Resource | Hard cap |
|---|---:|
| Valid parents | 6 |
| Reserved descriptor IDs | 18 |
| Actual descriptor files | 18 |
| Selected children | 6 |
| Eligibility audits | 6 |

All valid parents' charters, actual descriptors, and per-parent batch manifests must be complete and sealed before any descriptor receives a Layer-1 judgment. The global manifest is the barrier certificate. Parent order cannot be used to condition later generation on earlier quality.

## 6. Pass-4 outcome budget

Each frozen child receives at most one eligibility audit and exactly one type determination among the three S3-P2 types or `NO LEGAL PROBE TYPE`. Legal audit results are:

- `PROBE-ELIGIBILITY CANDIDATE — PI REVIEW REQUIRED`;
- `CLOSE BEFORE PROBE`;
- `PARK WITHOUT CREDIT`.

Eligibility confers no truth, novelty, proof, Idea, Program, paper-floor, ICLR, or probe-design/execution credit.

## 7. Pass-5 portfolio cap and overflow order

| Resource | Hard cap | Replacement/transfer |
|---|---:|---|
| Frozen portfolio candidates | 0–3 eligibility IDs | no fourth; no later replacement |
| Internal rank | none | IDs are administrative only |
| Candidate-versus-null audit | 1 per eligible candidate | no combined scarcity argument |

If more than three candidates independently pass candidate-versus-null, compare across parents lexicographically:

1. local decision-changing value;
2. native falsifier/certificate specificity;
3. bounded investment;
4. assumption realism;
5. quantifier clarity;
6. unresolved soft-risk burden.

At each criterion discard only a candidate strictly worse than the best remaining value. Do not average, score, introduce a seventh criterion, or use administrative ID as a tie-break. The selected set must be a uniquely justified prefix of at most three. If a tie straddles the final available slot after criterion 6, allocate none of the tied group for those contested slots; leave the slots empty and park the tied candidates without credit. A later rejection cannot promote them.

Excluded criteria: novelty feeling, expected positive result, proof convenience, fashion, domain coverage, source prestige, survivor scarcity, singleton status, sunk cost, and pressure to use all three slots.

## 8. Stable-ID table

| Artifact | ID rule | Unused/failed rule |
|---|---|---|
| admitted source | `R9-S01`–`R9-S10` in strict admission order | rejected/opened-only source gets no ID; no recycling |
| Object/parent | `R9-O01`–`R9-O06` in allocation order | closure retains ID; no refill |
| descriptor | `<R9-Oxx>-D01..D03` | unused/failure permanent; no fourth ID |
| child | `R9-Uxx` matching parent suffix | absent if no legal selected child |
| eligibility | `R9-Exx` matching child/parent suffix | absent if no frozen child |
| portfolio | the frozen `R9-Exx` only | no ranking/new scientific ID |

## 9. Permanent no-replacement ledger

The following counts are all zero: replacement domain, query batch, semantic concept, synonym, venue/database route, date window, source, full-text slot, lead slot, Object, parent, descriptor, selected child, runner-up, eligibility audit, probe type, portfolio candidate, route, falsifier, or post-result amendment. No unused capacity transfers across domains, parents, descriptors, children, eligibility records, or portfolio entries.

## 10. Zero, non-hit, and inconclusive semantics

- Zero admitted leads, Objects, valid parents, descriptors, selections, children, eligibility candidates, or portfolio entries is legal.
- Zero never lowers a gate or reopens a slot.
- Search/result non-hit, inaccessible text, timeout, proof/search/solver failure, and cap exhaustion are non-evidence.
- A route/falsifier-specific certified failure is not automatically full-proposition falsity.
- `INCONCLUSIVE — CLOSE/PARK WITHOUT CREDIT` is a terminal bounded-allocation result and grants no scientific credit or replacement.

## 11. Freeze and amendment rule

These caps, orders, IDs, barriers, selector semantics, and zero/no-replacement meanings are immutable after this file is hashed. A clerical repair is append-only, records time, reason, before/after bytes and hashes, and whether affected results had been observed, and changes no meaning. Any material or result-responsive change blocks execution; no yield or scarcity justifies amendment.

## 12. Legal execution terminals

- `PHASE 1R9 INTAKE COMPLETE — REQUEST PI REVIEW OF FROZEN PROBE-ELIGIBILITY PORTFOLIO`
- `PHASE 1R9 INTAKE COMPLETE — NO LEGAL PROBE-ELIGIBILITY CANDIDATE`
- `PHASE 1R9 EXECUTION BLOCKED — [exact reason]`

No terminal authorizes probe design or execution.
