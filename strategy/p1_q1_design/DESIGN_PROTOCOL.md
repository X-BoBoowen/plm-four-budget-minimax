> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

# Minimal Q1 Generative-Validity Contract Design Protocol

**Status:** `FROZEN — DESIGN AND FALSIFICATION ONLY — NONAUTHORITATIVE`  
**Freeze/input-cutoff time:** `2026-08-10T14:18:57.8792621+08:00`  
**PI design authorization:**
`APPROVE DESIGN OF MINIMAL Q1 — ONE-SHOT PRE-LAYER1 GENERATIVE-VALIDITY CONTRACT`  
**Observation state:** nonblind. The Phase 1R9 zero result, all nine descriptor
bytes and verdicts, the postmortem attribution, and the Q1 recommendation were
known before this protocol. No Q1 state machine, provenance system, contract,
predicate, patch diff, contract-freeze manifest, regression result,
adversarial-control result, red-team verdict, or terminal design decision had
been written before this protocol freeze.

## 1. Authority and design objective

The sole objective is to design and attempt to falsify a minimal,
outcome-independent, one-shot
`POST-RAW-FREEZE / PRE-LAYER1 GENERATIVE-VALIDITY CHECK` beneath S3-P2 and
the adopted P1 architecture.

The design succeeds only if frozen descriptor bytes and explicitly cited
frozen parent loci determine every GV predicate mechanically; all candidate
bytes freeze before any GV output; nonpass is terminal for the ID; and GV is
cleanly separated from Layer-1 scientific judgment.

This protocol does not authorize adoption, amendment, validator execution,
successor identity/configuration/execution, research intake, or any scientific
work.

## 2. Frozen authority/input corpus

SHA-256 is over exact file bytes. The complete input corpus contains 43 files.
The current P1 design-tree recomputation contains the same 11 component files
as its adoption record and equals
`B4D01A7DAB8F4BF27EFA46A2CCF54D2D31E324C7A65407E2864F4535C60ED83B`.

| Input | SHA-256 |
|---|---|
| `<WINDOWS_USER_PROFILE>/.codex/attachments/69044d1a-9220-42af-be87-702d016c3da9/pasted-text.txt` | `E128EDB00C3616B7752C2A03A6610EF23BA8C5FDF5CD257D0B918BFF7EF155FF` |
| `strategy/FINAL_STRATEGY.md` | `795F86E82EF4A73811242C360232D2B0107134635DBB8D410E8D5CE946AF3A5C` |
| `strategy/S3_P2_AMENDMENT.md` | `4714CEF1D3DDCBBD4369C4FD5D7A3087F14709B7E65E6BA7568178DBE8722CEF` |
| `strategy/P1_INTAKE_GOVERNANCE.md` | `00324DA5A3E8DA550D223D9D78AF27D63F931D3A4AD677DB3CB53D0E0FBA29DD` |
| `strategy/p1_design/ARCHITECTURE_CANDIDATES.md` | `F1AAD52F5BF04423BD4543FF189D3F68F72E6F8AC1C36326BA37B5FC91F449CF` |
| `strategy/p1_design/BUDGET_AND_STOP_RULES.md` | `BA59F40130E570EE03469BF6EBD1A4BE3B8EF595456AA63C15BB64ABBC65B498` |
| `strategy/p1_design/DESIGN_PROTOCOL.md` | `A6C85C4CD8D7A72CFC5F3B7B0117A5A722B45B997B1B3DBFC3AD982E96ED1A24` |
| `strategy/p1_design/FINAL_DESIGN_RECOMMENDATION.md` | `A1347F7D3B51F0167125C2AA87B9A98AD3839A22EC229318AEA34312A15DC466` |
| `strategy/p1_design/LINEAGE_AND_TOMBSTONE_SPEC.md` | `22F2A9CEC66B63174A352A567B9A11AA97674AB028377D3D42321A018F1DB689` |
| `strategy/p1_design/NORMATIVE_CAP_SEMANTICS.md` | `84E12DB8244FD664EB032F434D2186EA957EE53D27F087F2CDF5C8688AA0D380` |
| `strategy/p1_design/OBJECT_EXACTNESS_SPEC.md` | `5C6DA9B30F701EE2C2FF9488C937EC3FCC184D028D36FC20CEB868727CF03648` |
| `strategy/p1_design/SELECTION_PROTOCOL.md` | `6C814AAB60E7342E6CDD73203835D7CE2AD35BF1C4440011D61BC1ABB62C8910` |
| `strategy/p1_design/SLATE_GENERATION_SPEC.md` | `486BE70A98D5813926F0AF6CE49A5CDB9474867136E220DE430321A2D5B35E0E` |
| `strategy/p1_design/TIME_CENSORED_BACKTEST.md` | `6D88B2B1389D4ADD88D4C6292AF2E17830F2D5CA02BC2C042359824C079BFBD3` |
| `strategy/p1_design/UNCERTAINTY_DESCRIPTOR_SCHEMA.md` | `2B5615702E5D9C8F51B417B3EAD88DE4CDF144350396ACA70B997366342D45A6` |
| `strategy/phase1r9/EXECUTION_PROTOCOL.md` | `0B0669C956F5437DA8D41B30F44D395510C1748D4A468CCA683649791E2D84E7` |
| `strategy/phase1r9/OBJECT_CARD_SCHEMA.md` | `D8968B6DBF92D07FF61EA819347CC1ACB4B1AAB6E5635E9272BDD92D0EC943E6` |
| `strategy/phase1r9/objects/R9-O02/OBJECT_CARD.md` | `715B9AF55A5E848D3622871EFBAC561D4E859FD1A5A197074A7C96E5B5BCA13B` |
| `strategy/phase1r9/objects/R9-O03/OBJECT_CARD.md` | `63FA757425AD10F50B9FE6425723B2119E3DAFB46F4AA3C85192D919FB5ED6B2` |
| `strategy/phase1r9/objects/R9-O06/OBJECT_CARD.md` | `A7EE876E3F2B2A1B33A5F8000F8A5344F2E74B6334C322D0DECA37D447BE58E6` |
| `strategy/phase1r9/descriptors/R9-O02/GENERATION_CHARTER.md` | `DB8B9548C3613900DD3CD01F864A829A04A9B9E72A73D2DE2E256C39CEDC2586` |
| `strategy/phase1r9/descriptors/R9-O03/GENERATION_CHARTER.md` | `B686D566B47FF31B96CA2DF25227E5B6050AD23498BA38A727BC7F5C750296A4` |
| `strategy/phase1r9/descriptors/R9-O06/GENERATION_CHARTER.md` | `253FFF2636BD1D41081898A377813526107FF51A37DBE33ECF0C60314FB5711F` |
| `strategy/phase1r9/descriptors/R9-O02/R9-O02-D01.md` | `01115BA8762E02C244AFE6D14223E3E703840EA4196B2DB531D5A819483BB827` |
| `strategy/phase1r9/descriptors/R9-O02/R9-O02-D02.md` | `F57C5D99A1BB0A68B8DDF0110AF475544FF5D54ACE8FCB562B26E77A63746778` |
| `strategy/phase1r9/descriptors/R9-O02/R9-O02-D03.md` | `A2869F506E833644A7B612A9C27DD29F41D424A5AB96B923A70A61DFFC726919` |
| `strategy/phase1r9/descriptors/R9-O03/R9-O03-D01.md` | `2A6E46721BE61D4D90E6C1412345F20829C710817F8F59105617EE46D11504C0` |
| `strategy/phase1r9/descriptors/R9-O03/R9-O03-D02.md` | `083DB0895E8DC99C7CC50C7C3A1239D3456FFE4B128BEB1734B5D4F5386F31B2` |
| `strategy/phase1r9/descriptors/R9-O03/R9-O03-D03.md` | `7C51C94E2A89F179B305D5FEF680DACB498F12700411F991A91ABE236D0A96B2` |
| `strategy/phase1r9/descriptors/R9-O06/R9-O06-D01.md` | `B663388CFB5852A2D72174F043124225963EE2E8D11AD5599A7FAC7C90572E60` |
| `strategy/phase1r9/descriptors/R9-O06/R9-O06-D02.md` | `5324B0E94F3B9D31DBDDD2A4D58D20DB4CA1539D8142DE1450D289C219117C49` |
| `strategy/phase1r9/descriptors/R9-O06/R9-O06-D03.md` | `740603AF9D5496745A0402720B7B70652E5B9F8A848565E5469F1A92C98A475C` |
| `strategy/phase1r9_postmortem/AUDIT_PROTOCOL.md` | `ADECA6BFD91889FF6528EA94350CB1646EE8E5157E729848E6B83693E6922C8D` |
| `strategy/phase1r9_postmortem/FAILURE_ATTRIBUTION_MATRIX.md` | `78BBBCB7E4DD6C9ECCBD2145CD3D63722C403E38B1FD103C82461C12F7836AA8` |
| `strategy/phase1r9_postmortem/FINAL_RECOMMENDATION.md` | `D30EECA740FFB8EA2384C7440F50FE116BE2C21FC18F8A62C64F7826BE7BC8C8` |
| `strategy/phase1r9_postmortem/FREEZE_AND_CLERICAL_INTEGRITY_AUDIT.md` | `87F694B90E5652194DA50F5EAF89883D369777D2905EE1841D6FEA1EAEFB30C9` |
| `strategy/phase1r9_postmortem/GENERATION_SCHEMA_CONSISTENCY_AUDIT.md` | `9B508974523A137902A95E392C6753F334BABEE26A24E67C2D6ADF96B03ECB1B` |
| `strategy/phase1r9_postmortem/PARENT_SOURCE_ADEQUACY_AUDIT.md` | `469FD9808442D6423A39C44D8834A539915B5FBBDCF26EBDCDEC6686DD80DF6C` |
| `strategy/phase1r9_postmortem/Q0_Q3_STRATEGY_COMPARISON.md` | `DE6366EBB4767B409DBF74D9D08350FCF36E7904E4C8811C9D27D6F3B955687B` |
| `strategy/phase1r9_postmortem/TIME_CENSORED_BACKTEST.md` | `2451F82A37F937A7B1400385C1165330967E16B20955906945DED612BAD1D2BA` |
| `review/PHASE1R9_POSTMORTEM_RED_TEAM.md` | `919518E983E652754C37021AA066C681E9703940454F873A2D566D08C4FA2AC0` |
| `DECISION_LOG.md` | `B7716FEE90307A4D201AC8F51FC3E6908F72191FBCE967E52DC054820C44304E` |
| `PROJECT_STATE.md` | `819F61EA5ADF3D4457E77B622BF25E13453E62AEBAC4AB08A00DADE9D4F3F8A3` |

Required expected hashes match: P1 canonical tree, postmortem protocol,
postmortem final recommendation, and current `PROJECT_STATE.md`. Any later
unexplained authority mismatch blocks certification; history may not be
reconstructed.

## 3. Explicit non-goals

The design will not:

- edit S3-P2, P1, Phase 1R9, postmortem, literature, descriptor, or prior
  review evidence;
- create or repair a scientific Object, descriptor, uncertainty, child,
  eligibility candidate, probe, theorem, proof, counterexample, experiment,
  Idea, Program, or paper;
- add a source, access primitive, oracle, instance restriction, scientific
  assumption, result-conditioned definition, K slot, replacement, refill,
  selector criterion, Layer-1 gate, or Layer-2 criterion;
- claim a future survivor, scientific-success improvement, slot recovery, or
  scientific credit from the R9 replay;
- execute a validator or successor intake.

## 4. Artifact and irreversible-order protocol

The only legal write order is:

1. freeze this `DESIGN_PROTOCOL.md` and record its hash;
2. write, in design-only form,
   `STATE_MACHINE_AND_SEALS.md`, `PRIMITIVE_PROVENANCE_SPEC.md`,
   `GENERATIVE_VALIDITY_CONTRACT.md`, `PREDICATE_LEDGER.md`, and
   `NONAUTHORITATIVE_PATCH_DIFF.md`;
3. freeze those five exact bytes in `CONTRACT_FREEZE_MANIFEST.md`;
4. only after that freeze, create
   `REGRESSION_AND_ADVERSARIAL_TESTS.md`,
   `MINIMALITY_AND_COMPATIBILITY_AUDIT.md`, and
   `review/P1_Q1_DESIGN_RED_TEAM.md`;
5. create `FINAL_DESIGN_RECOMMENDATION.md` without modifying the frozen core;
6. update `DECISION_LOG.md`;
7. update `PROJECT_STATE.md` last;
8. perform only read-only verification.

Tests may expose a failure but may not trigger an amendment, Q1.1, substitute
contract, or repaired core artifact.

## 5. Mandatory state-machine acceptance condition

The core must instantiate exactly:

```text
frozen parent
→ freeze generation charter + GV contract
→ preallocate K IDs
→ author all candidate descriptors once
→ freeze/hash every actual candidate byte
→ freeze raw batch manifest
→ run GV predicates on all frozen candidates
→ freeze GV verdict register
→ Layer 1 scientific fatal screen on GV-pass candidates only
→ Layer 2 selection
```

GV never reads a mutable draft. All actual candidate bytes freeze before any
GV result exists or is exposed. A GV-nonpass ID is terminal, consumes its
preallocated slot, receives zero credit, and has no edit, repair, rerun,
replacement, refill, transfer, or regeneration edge. A validator/system-level
authority or contract failure blocks the phase; an individual deterministic
predicate nonpass closes only that ID.

## 6. Design acceptance bar

A certifiable Q1 must provide:

- a minimal primitive-provenance grammar that distinguishes `INHERITED`,
  `DESCRIPTOR-LOCAL DEFINITION`, and `FIXED ADMINISTRATIVE CONSTANT`;
- only stable finite predicates over frozen bytes and exact parent references;
- finite-valued deterministic outputs with pass/fail/inconclusive certificates;
- symbol-renaming and topic/author/venue/expected-result blindness;
- no repair suggestions, score, ranking, or scientific judgment;
- exact preservation of the 24-field schema, Object schema, S3-P2, K=3,
  simultaneous generation, no replacement/refill, Layer 1, Layer 2,
  zero-credit, and parent/domain-exhaustion semantics;
- successful frozen R9 regression and at least twelve abstract adversarial
  controls, including all mandated boundary tests.

## 7. Fatal kill criteria

Q1 cannot be recommended if any of the following occurs:

1. a validator must read mutable bytes;
2. a GV verdict can cause edit, repair, rerun, replacement, fill, transfer, or
   regeneration;
3. a predicate needs truth, standardness, collision, centrality, importance,
   feasibility, proof, novelty, source-prestige, selector, or expected-yield
   judgment;
4. output suggests a missing map, norm, class, threshold, relation, or other
   scientific content;
5. local definitions are required to be source primitives, or can silently add
   assumptions, access, or instance restrictions;
6. a predicate is not reproducible from frozen descriptor bytes and explicit
   parent loci;
7. either R9 standardness control is killed by GV;
8. any well-formed mandated adversarial control is killed by GV;
9. Object schema, S3-P2, K, selection, or no-replacement must change;
10. Q1 merely renames Layer 1 without an ex ante auditable first-pass contract;
11. design complexity/semantic judgment approaches Q2;
12. the frozen core needs amendment after tests.

No compensating score is allowed. Any item triggers the fail terminal and Q3.

## 8. No-amendment and evidence rules

This protocol cannot be amended. The five core artifacts cannot be changed
after `CONTRACT_FREEZE_MANIFEST.md`. Test failure is evidence against the
design, not permission to repair it. A clerical defect after freeze may only be
reported as a defect; it cannot be corrected in this round.

R9 regression may test timing and boundary separation only. It cannot use the
original fatal-screen label as validator input, claim that any descriptor
would survive, or infer future scientific value. Q3/null controls until a
future PI separately adopts a certified design.

## 9. Legal terminal

Exactly one final terminal is permitted:

- `Q1 DESIGN CERTIFIED — REQUEST PI ADOPTION REVIEW`
- `Q1 DESIGN FAILS MECHANICAL-SEPARATION BAR — RETAIN Q3 NULL`
- `Q1 DESIGN INCONCLUSIVE — RETAIN Q3 NULL`

Certification means only that the proposed governance design is mechanical,
bounded, and auditable. It provides no scientific or execution authority.
