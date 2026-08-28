# Nonauthoritative Minimal Q1 Patch Diff

**Status:** `PROPOSAL ONLY — DO NOT APPLY`  
**Authority effect:** none. The four target files remain byte-identical and
authoritative unless a future PI separately adopts a patch.

Only four P1 files require prospective normative wording. S3-P2, Object schema,
K=3, simultaneous generation, no replacement/refill, Layer 1, Layer 2,
zero-credit, and parent/domain-exhaustion semantics are unchanged.

## 1. `strategy/P1_INTAKE_GOVERNANCE.md`

### Proposed insertion after §7, paragraph 3

```diff
+ Before descriptor content, the future phase must freeze the exact
+ generative-validity contract and predicate-ledger hashes inside every common
+ generation charter. All actual descriptor bytes and the raw batch manifest
+ must freeze before any generative-validity output exists or is exposed.
+
+ The only permitted intermediate stage is the
+ POST-RAW-FREEZE / PRE-LAYER1 GENERATIVE-VALIDITY CHECK. It checks only the
+ frozen declaration/provenance grammar. A GV-nonpass ID is terminal, consumes
+ its preallocated slot, receives zero credit, and creates no edit, repair,
+ rerun, replacement, refill, transfer, or regeneration right. GV pass confers
+ no scientific credit and only permits the unchanged Layer-1 screen.
```

### Proposed replacement of the first sentence of §8

```diff
- Layer 1 applies only the frozen structural fatal gates, including ...
+ After the raw-batch GV register is frozen, Layer 1 applies its unchanged
+ frozen structural fatal gates only to GV-pass descriptors, including ...
```

No Layer-1 item or selector criterion is deleted, moved into GV, or weakened.

## 2. `strategy/p1_design/SLATE_GENERATION_SPEC.md`

### Proposed replacement of `Required state transition`

```diff
- frozen parent -> preallocated IDs -> capped batch generation -> simultaneous
- byte freeze/hash -> fatal screen -> unique selection -> one child ->
- eligibility audit
+ frozen parent -> freeze generation charter + GV contract -> preallocate K
+ IDs -> author all candidates once -> freeze/hash every actual candidate byte
+ -> freeze raw batch manifest -> run GV on frozen bytes -> freeze GV verdict
+ register -> Layer 1 on GV-pass candidates only -> unchanged unique selection
+ -> one child -> eligibility audit
```

### Proposed additions to §2 charter inventory

```diff
+ - exact GV contract/version/hash and predicate-ledger hash;
+ - fixed internal provenance/claim/dimension substructures within the existing
+   24 fields;
+ - zero GV invocation/output before raw batch seal;
+ - GV nonpass is terminal for the ID and creates no fill right.
```

### Proposed replacement of §5 first paragraph

```diff
- Before batch seal, only syntactic completion and prohibited-content checks
- may operate. ... Scientific fatal gates wait until after seal.
+ Before raw batch seal, only authoring under the published contract,
+ syntactic completion, prohibited-content and genuine-distinctness checks may
+ operate. No GV engine, structured GV report, scientific fatal screen or
+ selector output may operate. After raw batch seal, GV runs once on immutable
+ bytes. Scientific Layer-1 gates run only after the GV register freezes.
```

### Proposed new subsection between §§5 and 6

```diff
+ ## Post-raw-freeze generative-validity barrier
+
+ All actual candidate bytes and the complete raw inventory must be frozen
+ before any GV output. GV evaluates every actual ID without exposing partial
+ results. Nonpass closes that ID with zero credit and no repair, rerun,
+ replacement, refill, transfer or regeneration. Validator crash, authority
+ mismatch, nondeterministic replay or ambiguous contract blocks the phase and
+ does not reopen generation. GV pass gives no truth, novelty, standardness,
+ centrality, proof, selection or allocation credit.
```

## 3. `strategy/p1_design/UNCERTAINTY_DESCRIPTOR_SCHEMA.md`

The 24 field numbers, order, scientific purposes and no-appendix rule remain.
Only fixed non-scientific substructures are added inside six fields.

### Field 4 proposed suffix

```diff
+ End with an ACCESS PROVENANCE TABLE giving PID, finite access label, exact
+ inherited/derived source and availability time for every used primitive.
```

### Field 5 proposed suffix

```diff
+ End with exactly one CLAIM_ID/CLAIM_FORM, a typed quantifier prefix,
+ RESPONSE_IDS/PREDICTOR_IDS, a complete primitive registry, and the sorted
+ declared dependency graph. Each primitive is exactly INHERITED,
+ DESCRIPTOR-LOCAL DEFINITION, or FIXED ADMINISTRATIVE CONSTANT and carries
+ signature/domain/codomain/arity/dimensions/dependencies/effect declarations.
```

### Field 10 proposed suffix

```diff
+ Declare exactly one MECHANISM_ID, its primitive IDs and the unique CLAIM_ID.
```

### Field 13 proposed suffix

```diff
+ Cite the same CLAIM_ID and MECHANISM_ID and list all falsifier-input PIDs,
+ declared types and access labels. This adds no witness or construction.
```

### Field 19 proposed suffix

```diff
+ Use a DIMENSION REGISTRY with DIM_ID, symbol, range, finite role, used-by
+ PIDs and cap-scope tag for every dimension.
```

### Field 20 proposed suffix

```diff
+ Use an ASSUMPTION PROVENANCE TABLE containing only exact inherited
+ parent-path/hash/field/literal-locus rows, or state
+ NO DESCRIPTOR-LOCAL SCIENTIFIC ASSUMPTION. Local definitions are permitted
+ only with ACCESS/ASSUMPTION/INSTANCE_CLASS_EFFECT=NONE declarations.
```

### Proposed addition after `Fatal semantic tests`

```diff
+ GV formal nonpass is recorded externally before Layer 1 and is not a
+ scientific fatal verdict. Semantic honesty of access, assumptions, local
+ definitions, cap scope, circularity and mechanism identity remains Layer 1.
```

## 4. `strategy/p1_design/SELECTION_PROTOCOL.md`

### Proposed replacement of `Preconditions`

```diff
- Selection begins only after the parent, generation charter, all actual
- descriptors, and batch manifest are byte-frozen and hashed. ...
+ GV begins only after the parent, generation charter/GV contract, every actual
+ descriptor and the raw batch manifest are byte-frozen and hashed. Layer 1
+ begins only after one complete GV verdict register is frozen. It receives
+ GV-pass descriptors only. Layer 2 begins only after unchanged Layer-1
+ screening. Neither GV nonpass nor system block permits repair or replacement.
```

### Proposed insertion before `Layer 1`

```diff
+ ## Generative-validity barrier — formal checks only
+
+ Apply the frozen Q1 predicate ledger to raw-frozen bytes. The register emits
+ categorical certificates only, no score, ranking, scientific judgment or
+ repair suggestion. Standardness, collision, centrality, bypass, scientific
+ theorem drift, truth, feasibility, proof promise, novelty, importance,
+ source prestige, selector quality and expected yield are forbidden at GV and
+ remain in their existing later locations.
```

Layer 1 and Layer 2 wording otherwise remains unchanged.

## 5. Minimality accounting

Substantive proposed targets: exactly four existing P1 files. No target is
modified in this round. `OBJECT_EXACTNESS_SPEC.md` and the Object schema are
not changed; consequently parent-prose semantic inheritance cannot become a GV
certificate and stays at Layer 1. No new descriptor field, appendix, scientific
artifact, stage-A/stage-B formalization opportunity, or author feedback pass is
created.
