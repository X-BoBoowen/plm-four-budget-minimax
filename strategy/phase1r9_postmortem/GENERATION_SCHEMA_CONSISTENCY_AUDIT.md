# Phase 1R9 Generation Schema Consistency Audit

**Audit basis:** frozen `AUDIT_PROTOCOL.md`; immutable Phase 1R9 artifacts; no
new literature, descriptor, or scientific repair.  This audit separates (i)
constructive authoring, (ii) outcome-independent well-formedness, and (iii)
post-seal scientific screening.

## Executive verdict

**P1 text has material ambiguity.**  The design requires an exact descriptor
chain, but it does not unambiguously authorize a pre-seal, outcome-independent
semantic well-formedness check.  The Phase 1R9 executor followed the narrow
pre-seal permissions literally.  The resulting 7/9 authoring/adequacy defects
were therefore first *formally* rejected at Layer 1 even though their undefined
objects were visible in the sealed bytes.

This is not evidence that Layer 1 was too strict.  All nine original Layer-1
decisions remain correct.  It is also not evidence that any descriptor should
have survived.  It is evidence of a prospective governance ambiguity about
when closure/type/access/quantifier/dimension defects must become
decision-enforceable.

## Three different operations

1. **Constructive authoring.**  The generator must choose and write every new
   mathematical object, signature, domain/codomain, access rule, quantifier,
   dimension, equivalence relation, and noncircular observable needed by a
   descriptor.  This operation creates content and cannot be delegated to a
   checker.
2. **Outcome-independent well-formedness.**  A validator may ask whether every
   used symbol is defined, maps type-check, dimensions match, all quantifiers
   bind typed objects, the access claim is closed, and the candidate quantity
   does not use its proposed outcome.  It may not assess truth, importance,
   standardness, collision, centrality, or likely success; it may not fill a
   missing object.
3. **Post-seal scientific fatal screening.**  Layer 1 applies the frozen fatal
   gates to immutable bytes, including standardness, scientific adequacy, and
   collision.  It can exhaust a descriptor lineage but cannot repair or refill
   it.

Conflating (1) and (2) makes a neutral checker look like a second generator.
Conflating (2) and (3) hides the fact that basic closure failures can be caught
without looking at scientific outcomes.

## Clause-level consistency table

| Authority/artifact | Relevant requirement or permission | Natural reading | Interaction |
|---|---|---|---|
| `P1_INTAKE_GOVERNANCE.md` | The Object-to-descriptor chain must make types, domains/codomains, access, quantifiers and dimensions explicit; ill-typed or unavailable objects are fatal. | Exactness is a construction obligation, not optional prose polish. | Supports a pre-seal authoring contract and a neutral closure test. |
| `p1_design/SLATE_GENERATION_SPEC.md` | Before seal, only syntactic completion and prohibited-content checks may operate. | “Only” can exclude semantic type/reference/dimension validation even when outcome-independent. | Tensions with the enforceable exactness requirement. |
| `p1_design/DESCRIPTOR_SCHEMA.md` | Field 3 is a mathematical-object “skeleton”; later fields request exact scope, signatures/concepts, access, ties and dimensions; a child may only formalize content already fixed. | “Skeleton” permits abstraction, but child non-expansion requires enough exact content to already exist. | Boundary between permitted abstraction and fatal incompleteness is not operationally enumerated. |
| Phase 1R9 `EXECUTION_PROTOCOL.md` | Generation may perform syntactic completion, prohibited-content and distinctness checks; scientific/fatal screening waits until after seal. | Faithfully narrows the generation-time checks. | Does not clearly classify reference/type/dimension closure as syntactic or semantic. |
| Phase 1R9 generation charters | Import schema and exactness duties but focus on simultaneous generation, no observation and no repair. | They prevent result leakage and sequential repair. | They do not add a field-complete closure checklist for newly coined objects. |
| Phase 1R9 fatal screens | Apply Gate 3 and other fatal gates to immutable descriptors. | Proper place for scientific judgment. | Correctly killed all nine frozen bytes; too late to distinguish an avoidable malformed draft from a scientifically bad, well-formed one before it consumes a slot. |

## Was exactness required before writing?

Yes as a substantive authoring obligation.  The hierarchy never licenses
undefined maps or unstated domains.  But “required” and “checked before seal”
are different.  Phase 1R9 lacked an explicit, machine-like pre-seal acceptance
contract saying exactly which closure predicates a descriptor must satisfy
before it can enter the K-limited batch.

The ambiguity is material because a reasonable strict executor can reach two
different compliant procedures:

- treat closure/type/dimension/reference checking as “syntactic completion” and
  reject an unsealable draft before the batch is frozen; or
- treat any mathematical validity check as forbidden pre-seal scientific
  screening and defer it to Layer 1, as Phase 1R9 did.

Neither reading may add content.  Only the first prevents an incomplete draft
from irreversibly occupying a simultaneous-slate slot.

## Descriptor-by-descriptor observability

Seven failures were visible from the bytes without outcome information:
`R9-O02-D01`, `D02`, `D03`; `R9-O03-D01`, `D02`; and `R9-O06-D01`,
`D02`.  Their first defects are missing classes, map signatures,
metrics/norms, local conventions, decompositions, or a noncircular observable.
A neutral reference/type/access/quantifier/dimension checker could reject the
same bytes without deciding whether the proposed theorem is true or novel.

The other two failures—`R9-O03-D03` and `R9-O06-D03`—require scientific
information about standardness or elementary non-identification.  They belong
after the seal and are not candidates for a generative-validity check.

## Structural false-negative mechanism

The observed process contains a **garbage-slot lock-in mechanism**:

> a substantively incomplete draft can pass the narrow pre-seal operations,
> consume one of K simultaneous immutable slots, and then die at the first
> post-seal gate without repair or refill.

This mechanism can reduce the chance that a *properly authored* candidate is
ever represented in a bounded slate.  That is a process-level false-negative
risk, not proof that any unrepresented scientific candidate exists and not a
license to repair an observed failure.

## What the audit does not establish

- It does not establish that Phase 1R9 had a scientific survivor.
- It does not establish that the three parents could support one.
- It does not weaken Layer 1 or reclassify any fatal result.
- It does not authorize a second generation pass, repair, refill, or new phase.
- It does not show that more descriptors would improve yield.

## Consistency disposition

The minimal prospective issue is enforceability: future authors need a frozen,
outcome-independent definition of “sealable mathematical descriptor.”  The
issue is narrower than redesigning P1 and broader than merely asking the same
executor to “be more careful.”  Whether to design such a patch is compared in
`Q0_Q3_STRATEGY_COMPARISON.md`; no amendment is adopted here.

