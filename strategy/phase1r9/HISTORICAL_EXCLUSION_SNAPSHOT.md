# Phase 1R9 Historical-Exclusion Snapshot

**Protocol:** `strategy/phase1r9/HISTORICAL_EXCLUSION_PROTOCOL.md`  
**Frozen protocol SHA-256:** `04CDFEAA64DA053B5053E0FF5AEB1EC9471FB1FE5D5698DD84892B7BEAC2CAD9`  
**Snapshot cutoff:** `2026-08-10T01:18:22.7573013+08:00`  
**Canonical input tree:** `F3F98C507E15A3F3D3E2F4C6E37E742C7026707C10C4FD026183F7012FD078EA`

This is a no-credit historical fact snapshot. It neither evaluates a new direction nor treats a field name as an exclusion.

## 1. Complete 30-field resolution rule

Every `R9-HX-*` family below resolves all 30 required fields. `NR` means exactly `UNKNOWN / NOT RECORDED`; it is not inferred.

For legacy rows imported from the byte-frozen Phase 1R8 manifest
`strategy/phase1r8/HISTORICAL_EXCLUSION_MANIFEST.md` (SHA-256
`F56DC0EB01A091E33F5F28CEFBD06A6155AC455A1C11D6E7C328E2E1D2E9AF95`), the import is deterministic:

1. new `R9-HX-*` ID = field 1;
2. aliases in the cited legacy row = field 2;
3. cited manifest row plus its embedded source locus = fields 3 and 30;
4. legacy disposition = field 4;
5. new five-class status = field 5;
6. register phase = field 6;
7. authority confidence = field 7;
8. legacy `ML problem` cell = field 8;
9. native learner/system = `NR` unless explicitly named in that cell = field 9;
10. left side of `Native input; unavailable information` = field 10;
11. right side of that cell = field 11;
12. output/action = `NR` unless explicitly stated = field 12;
13. feedback/interaction = `NR` unless explicitly stated = field 13;
14. left side of `Target; mathematical object` = field 14;
15. right side of that cell = field 15;
16. left side of `Exact uncertainty; native falsifier` = field 16;
17. assumptions = `NR` unless explicitly stated = field 17;
18. quantifier order = `NR` unless explicitly stated = field 18;
19. compute/oracle model = `NR` unless explicitly stated = field 19;
20. right side of `Exact uncertainty; native falsifier` = field 20;
21. left side of `Closest theorem community; first fatal gate` = field 21;
22. right side of that cell = field 22;
23–29. the cited boundary bundle below;
30. legacy row's embedded source locus = field 30.

Thus a legacy row, its import row below, and its boundary bundle jointly form one complete 30-field card; no field is omitted.

## 2. Boundary bundles for fields 23–29

| Code | 23. Prohibited equivalent reformulations | 24. Boundary | 25. Explicitly unexcluded adjacent space | 26. Child-versus-parent scope | 27. Cannot infer | 28. Future comparison | 29. No-revival rule |
|---|---|---|---|---|---|---|---|
| `H` | same interface/target/mechanism/fatal scope under renaming, noncore constants, weaker cosmetic assumptions, or new application story | exact adjudicated formulation and equivalent lineage only | materially changed interface, target, mechanism, quantifiers, or scientific object | only IDs in field 2; no broader parent unless expressly included | broad-domain impossibility, novelty of neighbors, or universal theorem falsity beyond the fatal certificate | compare all eight axes and exact fatal scope | exact lineage cannot silently return; material difference requires new authority and no inherited credit |
| `P` | renaming the parked/inconclusive/allocation-stopped record as a fresh object | exact no-credit process/allocation lineage only | proposition truth and materially distinct scientific routes remain unresolved | parent/domain is not exhausted unless separately certified | theorem falsity, domain worthlessness, or novelty | compare exact lineage and allocation-stop scope | no silent exact-ID/lineage revival; no scientific-death claim |
| `I` | reopening the same frozen parent under a new child name without new phase authority | exact inactive parent only | ungenerated children and broader domain remain scientifically unexhausted | selected-child death is separate and narrower | parent/domain exhaustion, proposition falsity, or absence of better children | future snapshot plus P1 eight-axis comparison if separately authorized | parent remains inactive; no same-phase or automatic reuse |
| `W` | using surface differences to avoid a required adjacency comparison | warning only; cannot kill | all space not proven identical remains open | no parent or child death follows | collision, falsity, or novelty | targeted field-level comparison required in a future authorized phase | warning persists until resolved; no exclusion credit |
| `G` | treating governance, templates, protocols, hashes, or audits as scientific objects | administrative record only | all scientific space | no scientific parent/child relation | scientific truth, falsity, novelty, importance, or domain exhaustion | only governance/authority consistency | cannot be cited as a scientific exclusion |

## 3. Legacy canonical-family import register

`H` = `HARD SCIENTIFIC EXCLUSION`; `P` = `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY`. Rows HX-007, HX-065 and HX-066 are deliberately omitted here and split in §4.

| New ID | Legacy row / canonical aliases | Authoritative disposition | Status/bundle | Phase | Confidence | Exact source position |
|---|---|---|---|---|---|---|
| `R9-HX-001` | HX-001 / G01 | `DEMOTE` | P | Round 1 | HIGH | R8 manifest §3 row HX-001; embedded `FAILURE_FUNNEL.md` A:G01 |
| `R9-HX-002` | HX-002 / G02 | `CLOSED/KILL` | H | Round 1 | HIGH | R8 manifest §3 row HX-002; embedded A:G02 |
| `R9-HX-003` | HX-003 / G03 | `CLOSED/KILL` | H | Round 1 | HIGH | R8 manifest §3 row HX-003; embedded A:G03 |
| `R9-HX-004` | HX-004 / G04 | `CLOSED/KILL` | H | Round 1 | HIGH | R8 manifest §3 row HX-004; embedded A:G04 |
| `R9-HX-005` | HX-005 / G05 | `CLOSED/KILL` | H | Round 1 | HIGH | R8 manifest §3 row HX-005; embedded A:G05 |
| `R9-HX-006` | HX-006 / G06 | `CLOSED/KILL` | H | Round 1 | HIGH | R8 manifest §3 row HX-006; embedded A:G06 |
| `R9-HX-009` | HX-008 / G07-I02 | `DEMOTE/PARK` | P | Phase 3A/3B | HIGH | R8 manifest §3 row HX-008; `ideas/IDEA_RANKING.md` row I02 |
| `R9-HX-010` | HX-009 / G07-I03 | `KILL` | H | Phase 3A | HIGH | R8 manifest §3 row HX-009; `ideas/KILLED_IDEAS.md` I03 |
| `R9-HX-011` | HX-010 / G07-I04 | `KILL` | H | Phase 3A | HIGH | R8 manifest §3 row HX-010; killed ledger I04 |
| `R9-HX-012` | HX-011 / G07-I05 | `FAILED AT GENERATION` | H | Phase 2 | HIGH | R8 manifest §3 row HX-011; Idea pool I05 |
| `R9-HX-013` | HX-012 / G07-I06 | `KILL; ID RETIRED` | H | Phase 3A | HIGH | R8 manifest §3 row HX-012; killed ledger I06 |
| `R9-HX-014` | HX-013 / G07-I07 | `FAILED AT GENERATION` | H | Phase 2 | HIGH | R8 manifest §3 row HX-013; Idea pool I07 |
| `R9-HX-015` | HX-014 / G08, R6-RS04 | `CLOSED/KILL` | H | Rounds 1/6 | HIGH | R8 manifest §3 row HX-014; Round-6 generation kill RS04 |
| `R9-HX-016` | HX-015 / G09 | `CLOSED/KILL` | H | Round 1 | HIGH | R8 manifest §3 row HX-015; failure funnel A:G09 |
| `R9-HX-017` | HX-016 / P-R2-01 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-016; failure funnel C:P-R2-01 |
| `R9-HX-018` | HX-017 / P-R2-02, R2-G01 | `DEMOTE-NOT-THEORY` | P | Round 2 | HIGH | R8 manifest §4 row HX-017; Round-2 disposition board R2-G01 |
| `R9-HX-019` | HX-018 / P-R2-03, R2-G02 | `CLOSED/KILL` | H | Round 2 | HIGH | R8 manifest §4 row HX-018; Round-2 disposition board R2-G02 |
| `R9-HX-020` | HX-019 / P-R2-04 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-019; failure funnel C:P-R2-04 |
| `R9-HX-021` | HX-020 / P-R2-05 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-020; failure funnel C:P-R2-05 |
| `R9-HX-022` | HX-021 / P-R2-06 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-021; failure funnel C:P-R2-06 |
| `R9-HX-023` | HX-022 / P-R2-07 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-022; failure funnel C:P-R2-07 |
| `R9-HX-024` | HX-023 / P-R2-08 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-023; failure funnel C:P-R2-08 |
| `R9-HX-025` | HX-024 / P-R2-09 | `REJECTED` | H | Round 2 | HIGH | R8 manifest §4 row HX-024; failure funnel C:P-R2-09 |
| `R9-HX-026` | HX-025 / P-R2-10, R2-G03, R6-RS03 | `CLOSED/KILL` | H | Rounds 2/6 | HIGH | R8 manifest §4 row HX-025; R2-G03 collision; RS03 kill |
| `R9-HX-027` | HX-026 / F01, R3-S01 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-026; Round-3 records F01/S01 |
| `R9-HX-028` | HX-027 / F02 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-027; Round-3 record F02 |
| `R9-HX-029` | HX-028 / F03, R3-S02 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-028; Round-3 records F03/S02 |
| `R9-HX-030` | HX-029 / F04, R3-S04, R6-RS09 | `CLOSED` | H | Rounds 3/6 | HIGH | R8 manifest §5 row HX-029; S04 and RS09 records |
| `R9-HX-031` | HX-030 / F05 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-030; Round-3 record F05 |
| `R9-HX-032` | HX-031 / F06 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-031; Round-3 record F06 |
| `R9-HX-033` | HX-032 / F07, R3-S03 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-032; Round-3 records F07/S03 |
| `R9-HX-034` | HX-033 / F08 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-033; Round-3 record F08 |
| `R9-HX-035` | HX-034 / F09 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-034; Round-3 record F09 |
| `R9-HX-036` | HX-035 / F10, R3-S05 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-035; Round-3 records F10/S05 |
| `R9-HX-037` | HX-036 / F11 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-036; Round-3 record F11 |
| `R9-HX-038` | HX-037 / F12 | `CLOSED` | H | Round 3 | HIGH | R8 manifest §5 row HX-037; Round-3 record F12 |
| `R9-HX-039` | HX-038 / R4-O01 | `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT` | P | Phase 1R4B | HIGH | R8 manifest §6 row HX-038; R4-O01 kernel `RESULT.md` |
| `R9-HX-040` | HX-039 / R4-O02 | `CLOSE — DIRECT COLLISION` | H | Phase 1R4A | HIGH | R8 manifest §6 row HX-039; Round-4 object pool O02 |
| `R9-HX-041` | HX-040 / R4-O03 | `CLOSE — DIRECT COLLISION` | H | Phase 1R4A | HIGH | R8 manifest §6 row HX-040; Round-4 object pool O03 |
| `R9-HX-042` | HX-041 / R4-O04 | `CLOSE — DIRECT COLLISION` | H | Phase 1R4A | HIGH | R8 manifest §6 row HX-041; Round-4 object pool O04 |
| `R9-HX-043` | HX-042 / R4-O05 | `CLOSE — DIRECT COLLISION` | H | Phase 1R4A | HIGH | R8 manifest §6 row HX-042; Round-4 object pool O05 |
| `R9-HX-044` | HX-043 / R4-O06 | `CLOSE — DIRECT COLLISION` | H | Phase 1R4A | HIGH | R8 manifest §6 row HX-043; Round-4 object pool O06 |
| `R9-HX-045` | HX-044 / R5-O01 | `CLOSE — STANDARD MATHEMATICS` | H | Phase 1R5A | HIGH | R8 manifest §6 row HX-044; Round-5 object pool O01 |
| `R9-HX-046` | HX-045 / R5-O02 | `CLOSE — HISTORICAL REOPENING` | H | Phase 1R5A | HIGH | R8 manifest §6 row HX-045; Round-5 object pool O02 |
| `R9-HX-047` | HX-046 / R5-O03 | `CLOSE — STANDARD MATHEMATICS` | H | Phase 1R5A | HIGH | R8 manifest §6 row HX-046; Round-5 object pool O03 |
| `R9-HX-048` | HX-047 / R5-O04 | `CLOSE — DIRECT COLLISION` | H | Phase 1R5A | HIGH | R8 manifest §6 row HX-047; Round-5 object pool O04 |
| `R9-HX-049` | HX-048 / R5-O05 | `CLOSE — STANDARD MATHEMATICS` | H | Phase 1R5A | HIGH | R8 manifest §6 row HX-048; Round-5 object pool O05 |
| `R9-HX-050` | HX-049 / R5-O06 | `CLOSE — DIRECT COLLISION` | H | Phase 1R5A | HIGH | R8 manifest §6 row HX-049; Round-5 object pool O06 |
| `R9-HX-051` | HX-050 / R6-RS01, R6-P01 | `KILL — KERNEL NOT REPRESENTATIVE` | H | Phases 2R6/3R6 | HIGH | R8 manifest §7 row HX-050; Round-6 tournament final decision |
| `R9-HX-052` | HX-051 / R6-RS02 | `FAILED AT GENERATION` | H | Phase 2R6 | HIGH | R8 manifest §7 row HX-051; Round-6 generation kill RS02 |
| `R9-HX-053` | HX-052 / R6-RS05 | `FAILED AT GENERATION` | H | Phase 2R6 | HIGH | R8 manifest §7 row HX-052; Round-6 generation kill RS05 |
| `R9-HX-054` | HX-053 / R6-RS06 | `FAILED AT GENERATION` | H | Phase 2R6 | HIGH | R8 manifest §7 row HX-053; Round-6 generation kill RS06 |
| `R9-HX-055` | HX-054 / R6-RS07 | `FAILED AT GENERATION` | H | Phase 2R6 | HIGH | R8 manifest §7 row HX-054; Round-6 generation kill RS07 |
| `R9-HX-056` | HX-055 / R6-RS08 | `FAILED AT GENERATION` | H | Phase 2R6 | HIGH | R8 manifest §7 row HX-055; Round-6 generation kill RS08 |
| `R9-HX-057` | HX-056 / R6-RS10 | `FAILED AT GENERATION` | H | Phase 2R6 | HIGH | R8 manifest §7 row HX-056; Round-6 generation kill RS10 |
| `R9-HX-058` | HX-057 / R7-T01 | `FALSE TENSION / ACCESS MISMATCH` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-057; mapping kills T01 |
| `R9-HX-059` | HX-058 / R7-T02 | `FALSE TENSION / ACCESS MISMATCH` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-058; mapping kills T02 |
| `R9-HX-060` | HX-059 / R7-T03 | `HISTORICAL REOPENING` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-059; mapping kills T03 |
| `R9-HX-061` | HX-060 / R7-T04 | `DIRECT COLLISION` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-060; mapping kills T04 |
| `R9-HX-062` | HX-061 / R7-T05 | `HISTORICAL REOPENING` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-061; mapping kills T05 |
| `R9-HX-063` | HX-062 / R7-T06 | `OBJECT INVALID / NONOBSERVABLE` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-062; mapping kills T06 |
| `R9-HX-064` | HX-063 / R7-T07 | `DIRECT COLLISION` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-063; mapping kills T07 |
| `R9-HX-065` | HX-064 / R7-T08 | `NONREPRESENTATIVE MICROCOSM` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-064; mapping kills T08 |
| `R9-HX-072` | HX-067 / R7-T11 | `DOUBLE/MULTIPLE BREAKTHROUGH` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-067; mapping kills T11 |
| `R9-HX-073` | HX-068 / R7-T12 | `FALSE TENSION / ACCESS MISMATCH` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-068; mapping kills T12 |
| `R9-HX-074` | HX-069 / R7-T13 | `FALSE TENSION / ACCESS MISMATCH` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-069; mapping kills T13 |
| `R9-HX-075` | HX-070 / R7-T14 | `BELOW PAPER-THEOREM FLOOR` | H | Phase 1R7 | HIGH | R8 manifest §8 row HX-070; mapping kills T14 |

## 4. Explicit 30-field additions and required splits

For each row below, columns `1`–`22` and `30` are literal fields; `23–29` resolve through the cited bundle in §2. `NR` is explicit unknown/not recorded.

| 1 ID | 2 Historical IDs | 3/30 Primary source and position | 4 Disposition | 5 Status | 6 Phase | 7 Confidence | 8 ML problem | 9 Native learner/system | 10 Observed inputs | 11 Unavailable information | 12 Output/action | 13 Feedback/interaction | 14 Target | 15 Object/mechanism | 16 Exact scope | 17 Assumptions | 18 Quantifier order | 19 Compute/oracle | 20 Native falsifier | 21 Community | 22 Fatal/stop | 23–29 bundle |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `R9-HX-007` | G07 parent | `PROJECT_STATE.md` Phase 3B terminal; `ideas/IDEA_RANKING.md` active portfolio | G07 parked against null | `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY` | Phase 3B | HIGH | exact-setting offline RL under low IBE | offline learner | tuples/features | model/planner/occupancy | policy | offline | optimal-comparator regret | compatible-world program | whether any exact upper/lower/characterization clears full bar | frozen baseline | parent program then child portfolio | tuple-native computation only | portfolio/null audit | offline RL | null allocation after all ideas | P |
| `R9-HX-008` | G07-I01 | `ideas/KILLED_IDEAS.md` §Phase 3B; final tournament files | `PARK I01 AND RETURN TO FRONTIER MAPPING` | `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY` | Phase 3B | HIGH | one-sided optimality certificates | offline tuple learner | tuples/features | compatible models/occupancies/planner | policy | offline | robust regret | cross-model rectangle/selector | transition-ambiguous lemma plus tuple-only selector | exact frozen baseline | for all compatible models; selector exists | polynomial tuple-only promised | transition/occupancy countermodel | robust/offline RL | common proof-route and algorithmic blockage | P |
| `R9-HX-066` | R7-T09, R7-G01 | `programs/round7/frontier/ROUND7_MAP.md`; `PROJECT_STATE.md` Phase 2R7 | `POSSIBLE PREMATURE CLOSE — NO REVIVAL`; no Program | `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY` | Phases 1R7/2R7 | HIGH | exact learning–unlearning retained-state characterization | learner/unlearner | data, state, deletion tuples | counterfactual retraining internals | unlearned output | deletion sequence | realizability/minimal state | version-space/deletion-trace incidence | paper-level characterization parent | central arbitrary-deletion interface | universal class quantifiers | state-length model | deletion-trace hard family | unlearning/compression | null after all branch sketches failed | P |
| `R9-HX-067` | G01-U | `programs/round7/synthesis/GENERATION_KILLS.md` G01-U | `FAILED AT GENERATION` | `HARD SCIENTIFIC EXCLUSION` | Phase 2R7 | HIGH | upper characterization for retained-state unlearning | same as parent | same as parent | same as parent | upper theorem | deletion | universal inverse-compression upper | inverse-compression lemma | branch restated full open upper | parent assumptions | universal upper | NR | failure should imply lower but did not | unlearning | full-open-problem restatement/sub-floor special class | H |
| `R9-HX-068` | G01-L | same file, G01-L row | `FAILED AT GENERATION` | `HARD SCIENTIFIC EXCLUSION` | Phase 2R7 | HIGH | lower bound for retained-state unlearning | same as parent | same as parent | same as parent | lower witness family | deletion | memory lower bound | parity/communication obstruction | same-interface two-sided lower branch | parent assumptions | existential hard family/universal learner | NR | meaningful positive-regime test | unlearning/communication | missing same-interface positive regime; second bridge | H |
| `R9-HX-069` | G01-C | same file, G01-C row | `FAILED AT GENERATION` | `HARD SCIENTIFIC EXCLUSION` | Phase 2R7 | HIGH | deletion-response characterization | same as parent | same as parent | same as parent | controlling quantity | deletion | state complexity | response table/row complexity | observable noncircular characterization | parent assumptions | all datasets/deletions | NR | circularity test | unlearning/communication | proposed quantity was answer table/communication complexity | H |
| `R9-HX-070` | R7-T10, R7-G02 | `programs/round7/frontier/ROUND7_MAP.md`; Phase 2R7 state | `POSSIBLE PREMATURE CLOSE — NO REVIVAL`; no Program | `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY` | Phases 1R7/2R7 | HIGH | adaptive unknown-marginal sequential abstention | online learner | labeled feedback/history | latent clean/injected indicator | prediction/abstention | adaptive injection | expected combined error | concept-class restriction tree | paper-level finite-VC boundary parent | fixed unknown marginal and target | universal finite-VC/adaptive adversary | online | hard restriction tree | online/selective learning | null after merged fork failed representation/completeness | P |
| `R9-HX-071` | G02-U/L/C merged fork | `programs/round7/synthesis/GENERATION_KILLS.md` G02 row; `REPRESENTATIVE_KERNEL_AUDIT.md` | `KILL — NONREPRESENTATIVE/ONE-SIDED KERNEL AND DOUBLE-BREAKTHROUGH STACK` | `HARD SCIENTIFIC EXCLUSION` | Phase 2R7 | HIGH | upper/lower/characterization fork for abstention | same as parent | same as parent | same as parent | bounds/quantity | adaptive online | finite-VC boundary | robust certificates/restriction tree | certificate-or-hard-tree completeness mechanism | parent assumptions | universal class/adaptive adversary | NR | counterexample to completeness/representativeness | online learning | no completeness theorem; multiple independent lifts | H |
| `R9-HX-076` | R8-O01 | `strategy/phase1r8/OBJECT_LEDGER.md` row O01; postmortem matrix Chain 1 | inactive after U01 | `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | Phase 1R8 | HIGH | FL under history-dependent honest participation | federated server/clients | updates, participation history | counterfactual participation/objective | optimization update | nonstationary rounds | uniform objective performance | participation-weighted optimization | broad source-supported parent | source assumptions | NR | native distributed computation | adversarial participation process | federated optimization | sole child U01 failed; phase ended | I |
| `R9-HX-077` | R8-O02 | Object ledger O02; postmortem Chain 2 | inactive after U02 | `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | Phase 1R8 | HIGH | count debiasing with heterogeneous cooldown | federated aggregation system | client counts/cooldown history | counterfactual unbiased participation | debiased aggregate | cooldown Markov history | aggregation bias | count/cooldown process | broad source-supported parent | source assumptions | NR | native finite-state aggregation | heterogeneous cooldown chain | federated optimization | sole child U02 standard; parent not exhausted | I |
| `R9-HX-078` | R8-O04 | Object ledger O04; postmortem Chain 4 | inactive after U04 | `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | Phase 1R8 | HIGH | one nested condensed set across budgets | dataset-condensation learner | training data/budget registry | downstream true risks before training | ordered condensed set | train on prefixes | downstream performance | nested coreset/condensation | broad source-supported parent | source assumptions | NR | native training | budget-specific incompatibility | dataset condensation | sole child U04 standard; parent not exhausted | I |
| `R9-HX-079` | R8-O05 | Object ledger O05; postmortem Chain 5 | inactive after U05 | `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | Phase 1R8 | HIGH | causal target/replication allocation | experimental designer | finite samples/costs | intervention responses before sampling | allocation | sequential/finite sampling | design risk | joint target/replication budget | broad source-supported parent | source assumptions | NR | finite allocation | competing allocation instance | causal experimental design | sole child U05 noncentral; parent not exhausted | I |
| `R9-HX-080` | R8-O06 | Object ledger O06; postmortem Chain 6 | inactive after U06/E06 | `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | Phase 1R8 | HIGH | causal discovery with unknown off-target law | adaptive causal learner | attempted actions/outcomes | channel law/realized targets | graph decision | adaptive interventions | graph recovery | latent off-target channel | broad source-supported parent with scalable menu k | causally sufficient binary SCM setting | adaptive learner quantifiers | native transcript only | indistinguishable worlds | causal discovery | selected child failed eligibility exactness; parent not exhausted | I |
| `R9-HX-081` | R8-O07 | Object ledger O07; postmortem Chain 7 | inactive after U07 | `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | Phase 1R8 | HIGH | calibration-only PTQ future degradation | quantizer/calibration procedure | calibration set/model | future-draw labels/distribution details | quantized model | calibration then future draw | degradation risk | quantization/generalization | broad source-supported parent | source assumptions | NR | native CPU quantization | calibration-identical/future-different case | quantization | sole child U07 standard; parent not exhausted | I |
| `R9-HX-082` | R8-O03 | Object ledger row O03; postmortem Chain 3 | `CLOSE — STANDARD MATHEMATICS` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | finite bit-depth choice for stated bound | compression learner | displayed bound/finite b | NR | bit-depth choice | static | minimized bound | finite scalar minimization | optimize already stated upper bound | source assumptions | finite b | CPU arithmetic | direct scalar minimization | compression/generalization | routine finite minimization | H |
| `R9-HX-083` | R8-U01 | Uncertainty ledger row U01; postmortem Chain 1 | `CLOSE — RESTATES FULL OPEN PROBLEM` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | purported local FL uncertainty | inherited O01 system | inherited O01 inputs | inherited unavailable facts | algorithm existence | nonstationary rounds | parent target | universal algorithm-existence statement | claimed child equals full parent task | inherited | universal algorithm/instances | NR | strict-subproblem audit | federated optimization | no strict subproblem or honest cap | H |
| `R9-HX-084` | R8-U02 | Uncertainty ledger U02; postmortem Chain 2 | `CLOSE — STANDARD/ROUTINE` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | empirical-frequency control for cooldown chain | inherited O02 system | finite chain/count history | NR | concentration bound | Markov chain | frequency error | additive functional mixing | exact finite-chain microcase | inherited | finite chain/horizon | CPU | standard mixing inequality | Markov concentration | routine bound | H |
| `R9-HX-085` | R8-U04 | Uncertainty ledger U04; postmortem Chain 4 | `CLOSE — STANDARD/ROUTINE` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | ridge-prefix condensation microcase | inherited O04 learner | finite sufficient moments | NR | prefix predictor | nested prefixes | ridge loss | finite linear algebra | exact ridge moment microcase | inherited | finite dimensions/budgets | CPU | moment-equivalent datasets | linear regression/condensation | sufficient moments solve it | H |
| `R9-HX-086` | R8-U05 | Uncertainty ledger U05; postmortem Chain 5 | `CLOSE — NOT CENTRAL` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | three-node allocation separation | inherited O05 designer | finite causal samples | NR | allocation example | finite sampling | separation | three-node resource example | one example decides parent allocation? | inherited | existential example | CPU | bypass route | causal design | bypassable/noncentral | H |
| `R9-HX-087` | R8-U06, R8-E06 | U06 card fields 5/19; eligibility audit gate 3; postmortem Chain 6 | `NO LEGAL PROBE TYPE / CLOSE BEFORE PROBE` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | three-node off-target indistinguishability candidate | inherited O06 learner | attempted actions/outcomes | realized targets/channel law | graph distinction | adaptive | identifiability | pair of SCM/channel worlds | unrestricted finite-menu/real domain versus rational cap | three binary nodes; finite menu not cardinality-fixed | exists worlds/menu; forall learners/horizons | native transcript | exact cap-domain audit | causal discovery | exact dimension/cap mismatch; not proposition falsity | H |
| `R9-HX-088` | R8-U07 | Uncertainty ledger U07; postmortem Chain 7 | `CLOSE — STANDARD/ROUTINE` | `HARD SCIENTIFIC EXCLUSION` | Phase 1R8 | HIGH | finite-class PTQ calibration generalization | inherited O07 quantizer | calibration losses | future labels | risk bound | iid calibration/future | degradation | finite hypothesis class | calibration generalization microcase | inherited iid/finite class | finite class/sample | CPU | Hoeffding/union-bound check | learning theory/PTQ | standard concentration | H |
| `R9-HX-089` | G07 robust-decision adjacency | Phase 3B collision update and I01 formalization | `NO DIRECT COLLISION; DENSE ADJACENCY` | `ADJACENT COLLISION/REOPENING WARNING` | Phase 3B | MEDIUM | compatible-model offline decision | offline learner | tuples/features | models/occupancies | robust policy | offline | minimax regret | rectangle/robust decision diameter | whether I01 is an Ordec/robust-MDP specialization | exact baseline | NR | NR | theorem-field comparison | Ordec/robust MDP/partial identification | identity unresolved, no direct collision | W |
| `R9-HX-090` | R6-P01 spectral-lineage adjacency | Round-6 tournament collision audit | `NO DIRECT FULL-THEOREM COLLISION; DENSE NEIGHBORHOOD` | `ADJACENT COLLISION/REOPENING WARNING` | Phase 3R6 | MEDIUM | preconditioned spectral scaling | supervised learner | Gram/source/test data | population spectral tails | risk exponent | training dynamics | asymptotic risk | spectral/Tauberian/bimeasure | corrected hard-edge boundary adjacency | corrected program assumptions | asymptotic | NR | theorem-lineage comparison | spectral/Tauberian/random matrices | exact priority unresolved; program killed separately | W |
| `R9-HX-091` | R7-G01 adjacency | Round-7 frontier collision matrix and Phase 2R7 source audit | `NO DIRECT COLLISION; UNRESOLVED ADJACENCY` | `ADJACENT COLLISION/REOPENING WARNING` | Rounds 1R7/2R7 | MEDIUM | retained-state exact unlearning | unlearner | state/deletions | retraining internals | unlearned model | deletions | exactness/state length | deletion traces/version spaces | relation to dynamic compression/data structures | central interface | NR | NR | field-level theorem comparison | unlearning/compression/data structures | collision boundary unresolved | W |
| `R9-HX-092` | R7-G02 adjacency | Round-7 frontier collision matrix and synthesis source audit | `NO DIRECT COLLISION; UNRESOLVED ADJACENCY` | `ADJACENT COLLISION/REOPENING WARNING` | Rounds 1R7/2R7 | MEDIUM | adaptive abstention | online learner | feedback/history | injection indicator/marginal | predict/abstain | adaptive | combined error | certificate/restriction dimensions | relation to recent certificate dimensions | finite-VC | NR | online | theorem-field comparison | online/selective learning | equivalence unresolved | W |
| `R9-HX-093` | SRD-1, SRD-2, S3, S3-P2 | `strategy/FINAL_STRATEGY.md`; `strategy/srd2/`; `S3_P2_AMENDMENT.md` | governance adoption/amendment | `GOVERNANCE-ONLY / NOT AN EXCLUSION` | SRD-1/SRD-2 | HIGH | research-discovery governance | project process | historical records | future evidence | gates/allocations | staged | process integrity | bounded probe policy | strategy/audit scope only | governance assumptions | phase gates | NR | process red team | research governance | no scientific disposition | G |
| `R9-HX-094` | Phase 1R8 design/execution/postmortem | `strategy/phase1r8_design/`; `strategy/phase1r8/`; `strategy/phase1r8_postmortem/` | valid zero-portfolio execution and process audit | `GOVERNANCE-ONLY / NOT AN EXCLUSION` | Phase 1R8 | HIGH | intake process | project process | source/object/child records | ungenerated alternatives | intake decision | passes | zero portfolio | barriered one-child pipeline | process validity/attribution | governance rules | phase budgets | NR | execution/postmortem red team | research governance | no scientific family beyond separately listed records | G |
| `R9-HX-095` | P1 design, P1 adoption | `strategy/p1_design/`; `strategy/P1_INTAKE_GOVERNANCE.md`; P1 red team | adopted future governance | `GOVERNANCE-ONLY / NOT AN EXCLUSION` | P1 design/adoption | HIGH | future intake governance | project process | parent/descriptors | scientific results | selection protocol | batch freeze | process integrity | Architecture C/K=3 | governance semantics | P1 invariants | future phase | NR | design red team | research governance | no scientific content | G |
| `R9-HX-096` | Phase 1R9 identity | `strategy/phase1r9/PHASE_IDENTITY.md` | identity defined; no configuration | `GOVERNANCE-ONLY / NOT AN EXCLUSION` | Phase 1R9 identity | HIGH | administrative phase identity | project process | authority files | domains/search/research | identity | none | authority boundary | phase namespace/pass names | identity only | S3-P2/P1 | future gates | NR | integrity audit | research governance | no configuration or research | G |

## 5. Status totals

| Primary status | Families |
|---|---:|
| `HARD SCIENTIFIC EXCLUSION` | 74 |
| `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY` | 8 |
| `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED` | 6 |
| `ADJACENT COLLISION/REOPENING WARNING` | 4 |
| `GOVERNANCE-ONLY / NOT AN EXCLUSION` | 4 |
| **Total** | **96** |

Counts are a consequence of the frozen split/merge rules, not an optimization target.

## 6. Critical historical boundary findings

1. **G01/G02 ambiguity is disambiguated by ID.** Early G01 is a demoted process lineage (`R9-HX-001`); early G02 is a scientific kill (`R9-HX-002`). Round-7 `R7-G01` and `R7-G02` are separate process-only parent lineages (`R9-HX-066`, `R9-HX-070`); their generated branches are narrower hard exclusions (`R9-HX-067`–`071`).
2. **G07 is not one death.** The parent and I01/I02 are process/allocation parks (`007`–`009`); I03–I07 have their exact hard dispositions (`010`–`014`). Reward-only or failed-search evidence does not kill the parent domain.
3. **R4-O01 remains inconclusive.** `R9-HX-039` is process-only; cap exhaustion did not make its theorem false.
4. **All R5 exact objects remain closed.** Their direct-collision, standard-mathematics, or historical-reopening scopes are exact (`045`–`050`) and do not exclude their broad communities.
5. **R6-P01 is an exact Program kill, not phenomenon denial.** `R9-HX-051` closes the nonrepresentative frozen kernel/program; spectral adjacency remains only warning `090`.
6. **Round 7 parent versus branch scope is split.** `NO PROGRAM CLEARS PHASE 2R7` is not domain impossibility. Parent lineages are process-only; branch failures are exact and narrower.
7. **SRD-2 premature-close is process-only.** It appears in parent process lineages and governance family `093`; it creates no scientific revival or impossibility.
8. **Phase 1R8 has six inactive parents.** O01/O02/O04/O05/O06/O07 (`076`–`081`) were not scientifically exhausted by one chosen child. O03 and the six exact child/eligibility formulations (`082`–`088`) retain their narrower scientific fatal scopes.
9. **E06 is not proposition falsity.** `R9-HX-087` hard-excludes the frozen cap/domain-inconsistent eligibility formulation; it does not prove that no off-target indistinguishable pair exists.
10. **P1 is governance.** Families `095` and `096` cannot participate in future scientific identity comparison.
11. **Historical non-hit carries no novelty.** Every non-hit/inconclusive record is process-only or an explicit unknown; no family receives novelty credit.

## 7. Snapshot boundary

The snapshot excludes exact adjudicated scientific lineages and prevents silent process-lineage revival. It does not exclude any broad domain, does not demand eight-axis disjointness from all history, and does not authorize a future comparison. Warnings only identify where a separately authorized Object must make a targeted field comparison.
