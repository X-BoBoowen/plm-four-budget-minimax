# Minimal Primitive Provenance Specification

**Status:** `PROPOSED / NONAUTHORITATIVE / CORE-FREEZE INPUT`

## 1. Purpose and boundary

The provenance system makes declarations mechanically inspectable inside the
existing 24 descriptor fields. It does not decide whether a metric is natural,
a definition is useful, a source scientifically supports a choice, a claim is
true, or a local restriction is legitimate. Those questions remain Layer 1 or
later.

## 2. Three admissible primitive classes

Every key symbol used in fields 3–22 receives one unique `PID` and exactly one
class.

### `INHERITED`

Required source tuple:

```text
PARENT_ID; PARENT_PATH; PARENT_SHA256; PARENT_FIELD; LITERAL_LOCUS
```

The row repeats the inherited symbol, type/signature and access label used by
the descriptor. GV checks that the path/hash/field exist and that the literal
locus occurs in that field. Because existing P1 parents contain prose rather
than a machine-readable primitive registry, GV does **not** certify semantic
equivalence between the repeated declaration and parent prose. Any semantic
inheritance, access, assumption or instance-class mismatch remains Layer 1.

### `DESCRIPTOR-LOCAL DEFINITION`

The descriptor supplies once:

```text
PID; SYMBOL; FORMULA_OR_GRAPH; SIGNATURE; DOMAIN; CODOMAIN; ARITY;
DIMENSIONS; ACCESS_CLASS; DEPENDENCIES; TOTALITY_DECLARATION;
ACCESS_EFFECT=NONE; ASSUMPTION_EFFECT=NONE; INSTANCE_CLASS_EFFECT=NONE
```

It may define a total observable map, norm, metric, relation, equivalence
relation, aggregation, or convention from already declared primitives. It is
not required to be canonical or source-named.

GV checks only explicit closure and declared graph/type compatibility. It does
not prove mathematical totality, metric axioms, equivalence axioms,
measurability, naturalness, nontriviality, or the truth of the three effect
declarations. A formula that visibly contains an undeclared symbol, unavailable
dependency, unbound dimension, restricted signature inconsistent with its
declared domain, or response dependency fails the corresponding mechanical
predicate. Deeper semantic concealment remains Layer 1.

### `FIXED ADMINISTRATIVE CONSTANT`

Required row:

```text
PID; SYMBOL; VALUE; TYPE; ROLE; DEPENDENCIES=NONE;
ACCESS_EFFECT=NONE; ASSUMPTION_EFFECT=NONE; INSTANCE_CLASS_EFFECT=NONE
```

It may encode an ID, fixed display convention, confidence label, comparison
threshold already part of the descriptor's declared claim, or other notation.
It cannot grant information, restrict the scientific instance family, or be
chosen from an observed result.

## 3. Forbidden primitive statuses

Any key symbol with one of the following effective states produces GV
nonpass:

- `UNDECLARED`;
- `UNBOUND`;
- `TYPE-INCOMPLETE`;
- `PROVENANCE-MISSING`;
- `ACCESS-UNDECLARED`;
- `ASSUMPTION-UNDECLARED`;
- `DEPENDENCY-CYCLIC-BY-DECLARED-GRAPH`;
- `MULTIPLE-INCONSISTENT-CLAIM-FORMS`.

These are administrative/formal statuses, not scientific verdicts.

## 4. Fixed internal substructures in the 24 fields

No field or appendix is added.

### Field 4 — `ACCESS PROVENANCE TABLE`

Each row is:

```text
PID | ACCESS={OBSERVED,DERIVED-OBSERVED,ADMINISTRATIVE,UNAVAILABLE}
| SOURCE-PID/LITERAL-PARENT-LOCUS | AVAILABILITY-TIME
```

Any primitive used by the claim/route/falsifier must be OBSERVED,
DERIVED-OBSERVED, or ADMINISTRATIVE. UNAVAILABLE primitives may be named only
in forbidden/unavailable declarations and cannot be dependencies of a used
primitive.

### Field 5 — typed claim and primitive registry

Field 5 contains, in order:

1. `CLAIM_ID` and exactly one `CLAIM_FORM`;
2. a fully bound typed quantifier prefix;
3. `RESPONSE_IDS` and `PREDICTOR_IDS`;
4. the complete primitive registry rows described above.

Allowed claim-form tags are administrative shapes, not truth judgments:
`IMPLICATION`, `EQUIVALENCE/IDENTIFICATION`, `EXISTENTIAL-WITNESS`,
`SEPARATION-PAIR`, or `BOUNDED-STATUS`. The mathematical content remains the
descriptor author's one-shot content.

### Field 10 — mechanism ID

Exactly:

```text
MECHANISM_ID=<M1>; PRIMITIVE_IDS={...}; CLAIM_ID=<C1>
```

GV verifies only identity/reference equality. It does not judge whether the
named mechanism is genuinely central or whether two descriptions are
scientifically the same.

### Field 13 — falsifier input declaration

Exactly one falsifier concept cites the same `CLAIM_ID` and `MECHANISM_ID`, and
lists all input PIDs and their types/access labels. No witness or construction
is added.

### Field 19 — dimension registry

Each row is:

```text
DIM_ID | SYMBOL | RANGE | ROLE={FIXED,SCALABLE,INDEX,SHAPE,CAP}
| USED_BY_PIDS | CAP_SCOPE={EXHAUSTIVE,POSITIVE-ONLY,FALSIFIER-ONLY,NONEXHAUSTIVE}
```

GV checks declaration and token consistency only; honesty of exhaustiveness or
scientific scope remains Layer 1.

### Field 20 — assumption provenance table

Every assumption used is either:

```text
ASSUMPTION_ID | INHERITED | parent path/hash/field/literal locus
```

or the exact empty declaration:

```text
NO DESCRIPTOR-LOCAL SCIENTIFIC ASSUMPTION
```

Q1 permits local definitions but no descriptor-local scientific assumption.
Whether a purported definition semantically functions as an assumption is not
decided by GV unless the declared formula/signature/quantifier text exposes the
restriction mechanically.

## 5. Declared dependency graph

Nodes are all PIDs plus `CLAIM_ID`, `MECHANISM_ID`, route and falsifier concept
nodes. An edge `u -> v` means `u` explicitly depends on `v`. The graph is
specified as sorted adjacency rows. Every referenced node must exist.

Mechanical circularity rules:

- the full graph must be acyclic;
- no `PREDICTOR_ID` may have a directed path to a `RESPONSE_ID`;
- no local definition may depend on an `UNAVAILABLE` PID;
- route and falsifier concepts must both reach the same declared mechanism ID.

A syntactically acyclic graph can still conceal semantic circularity. GV must
pass such a case and leave it to Layer 1; pretending otherwise would add expert
judgment.

## 6. Mechanical limits caused by prose parents

Without a machine-readable parent primitive registry, Q1 can mechanically
verify only parent path/hash/field/literal-locus existence and consistency of
the descriptor's repeated declarations. It cannot mechanically certify:

- that a repeated type is the only valid interpretation of parent prose;
- that access is scientifically inherited rather than merely asserted;
- that a local definition does not semantically narrow the instance family;
- that an effect declaration is honest;
- that a source supports the choice of a local metric or relation.

Those checks remain Layer 1. Adding a parent registry or changing the Object
schema would exceed minimal Q1 and is forbidden in this design.

## 7. No-repair output discipline

A provenance failure certificate may report only PID, failed rule, cited byte
range/field, and frozen hashes. It cannot propose a map, norm, class, threshold,
relation, source locus, type, or alternative wording.

