# Q1 Predicate Ledger

**Status:** `PROPOSED / NONAUTHORITATIVE / CORE-FREEZE INPUT`  
**Fixed execution order:** `GV-P01` through `GV-P11`.  
**Common finite outputs:** `PASS`, `NONPASS:<REASON>`, or
`INSTANCE-INCONCLUSIVE:<REASON>`; the last two aggregate to GV nonpass.

Every rule below operates on frozen candidate bytes and referenced frozen
parent bytes only. No predicate emits a score or content suggestion.

## `GV-P01` — 24-field structure and disposition

1. **Predicate ID:** `GV-P01`.
2. **Exact input:** candidate bytes and candidate hash.
3. **Output:** `PASS`; `NONPASS:FIELD-COUNT`, `FIELD-ORDER`, `FIELD-DUPLICATE`,
   `DISPOSITION`; or `INSTANCE-INCONCLUSIVE:PARSE`.
4. **Executable rule:** parse numbered top-level fields; require exactly one of
   each integer 1–24 in ascending order and field 24's exact frozen string.
5. **Descriptor fields:** all, especially 24.
6. **Parent evidence:** none.
7. **Pass certificate:** ordered `(field-number,start-byte,end-byte)` vector and
   disposition-byte digest.
8. **Fail certificate:** first missing/duplicate/out-of-order field or exact
   disposition mismatch with byte offsets.
9. **Inconclusive:** field boundaries cannot be uniquely parsed under the
   frozen grammar.
10. **Symbol-renaming invariant:** yes; content symbols are ignored.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** unconventional formatting can be rejected despite
   equivalent prose; controlled prospectively by publishing the delimiter
   grammar.
13. **False-negative risk:** formally complete empty prose can pass P01; other
   predicates and Layer 1 remain required.
14. **Layer-1 boundary:** P01 never reads scientific meaning.
15. **Repair suggestion:** impossible; certificate identifies only field/byte.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** byte parser and digest uniquely determine
   the result.

## `GV-P02` — symbol/reference closure

1. **Predicate ID:** `GV-P02`.
2. **Exact input:** field-5 primitive registry; declared claim/mechanism/route/
   falsifier nodes; tokenized formal spans in fields 3–22.
3. **Output:** `PASS`; `NONPASS:UNDECLARED`, `DUPLICATE-PID`,
   `REFERENCE-MISSING`, `UNUSED-DECLARATION`; or instance parse inconclusive.
4. **Executable rule:** every nonreserved symbol/PID in a formal span must have
   exactly one registry row; every dependency/reference target must exist;
   registry PIDs must occur in at least one declared node or formula.
5. **Descriptor fields:** 3–22, principally 5, 10, 13, 15–20.
6. **Parent evidence:** only literal targets referenced by inherited rows;
   semantic source support is not used.
7. **Pass certificate:** sorted declared-token set, used-token set and equality
   digest.
8. **Fail certificate:** exact unbound/duplicate/missing PID and all byte
   occurrences.
9. **Inconclusive:** tokenizer cannot assign a reserved-versus-formal token
   uniquely.
10. **Symbol-renaming invariant:** yes under a consistent bijection.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** natural-language mathematical nouns not marked as
   formal spans can be disputed; adopting grammar must make marking explicit.
13. **False-negative risk:** two semantically different notions can share one
   declared symbol; Layer 1 handles scientific identity.
14. **Layer-1 boundary:** no synonym, naturalness, standardness or mechanism
   judgment.
15. **Repair suggestion:** none; only the unclosed token is reported.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** sorted token sets and grammar version are
   sufficient.

## `GV-P03` — declared type/domain/codomain/arity consistency

1. **Predicate ID:** `GV-P03`.
2. **Exact input:** primitive registry signatures, formulas' declared argument
   applications, and declared claim/falsifier input lists.
3. **Output:** `PASS`; `NONPASS:TYPE-INCOMPLETE`, `DOMAIN-MISMATCH`,
   `CODOMAIN-MISMATCH`, `ARITY-MISMATCH`; or instance inconclusive.
4. **Executable rule:** require a complete signature for every nonconstant
   PID; match each declared application arity and input/output type token by
   exact normalized equality; require relation/metric outputs to use their
   declared Boolean/nonnegative-real codomain tags.
5. **Descriptor fields:** 5, 10, 13, 15–16, 19.
6. **Parent evidence:** inherited path/hash/locus existence only; no semantic
   inference from parent prose.
7. **Pass certificate:** canonical signature table and application-unification
   trace containing only equality checks.
8. **Fail certificate:** PID/application plus expected and actual declared type
   tokens and byte offsets.
9. **Inconclusive:** an expression lies outside the frozen application grammar.
10. **Symbol-renaming invariant:** yes.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** mathematically equivalent but noncanonical type
   notations can mismatch.
13. **False-negative risk:** exact token equality does not prove semantic type
   correctness or totality.
14. **Layer-1 boundary:** scientific domain legality and hidden restrictions
   remain Layer 1.
15. **Repair suggestion:** none; no candidate type is proposed.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** canonical token equality yields the same
   trace.

## `GV-P04` — bound typed quantifiers

1. **Predicate ID:** `GV-P04`.
2. **Exact input:** field-5 quantifier prefix, claim formal spans and all bound
   variable occurrences.
3. **Output:** `PASS`; `NONPASS:UNBOUND`, `MULTIBOUND`, `SCOPE-ESCAPE`,
   `TYPELESS-QUANTIFIER`; or instance inconclusive.
4. **Executable rule:** every variable occurrence has exactly one dominating
   quantifier with a declared type/domain; no variable occurs outside its
   bracketed scope; the prefix is unique for `CLAIM_ID`.
5. **Descriptor fields:** 3, 5, 8–9, 13, 15–19, 22.
6. **Parent evidence:** none beyond cited inherited domain PIDs already checked
   elsewhere.
7. **Pass certificate:** abstract syntax tree of binders and occurrence-to-
   binder map.
8. **Fail certificate:** variable, conflicting/missing binder and byte ranges.
9. **Inconclusive:** scope delimiters do not parse uniquely.
10. **Symbol-renaming invariant:** yes, alpha-renaming specifically.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** informal equivalent quantification is rejected.
13. **False-negative risk:** a formally bound but scientifically wrong order
   passes; Layer 1 checks inheritance and theorem drift.
14. **Layer-1 boundary:** no judgment about whether quantifier order is useful,
   true or inherited.
15. **Repair suggestion:** none.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** binder AST is deterministic.

## `GV-P05` — dimension-role registry

1. **Predicate ID:** `GV-P05`.
2. **Exact input:** field-19 dimension registry, all signatures and formal spans
   containing dimension IDs.
3. **Output:** `PASS`; `NONPASS:DIM-UNBOUND`, `DIM-RANGE-MISSING`,
   `DIM-ROLE-MISSING`, `SHAPE-MISMATCH`, `CAP-SCOPE-MISSING`; or inconclusive.
4. **Executable rule:** require one registry row per dimension; require range,
   one finite role tag and one cap-scope tag; mechanically unify declared shape
   vectors by token equality.
5. **Descriptor fields:** 5, 13, 15–19.
6. **Parent evidence:** literal parent dimension locus only for inherited dims.
7. **Pass certificate:** sorted dimension table and shape-unification trace.
8. **Fail certificate:** dimension ID and missing/mismatched declaration.
9. **Inconclusive:** shape grammar cannot parse a declared signature.
10. **Symbol-renaming invariant:** yes.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** equivalent reshaping/isomorphism is not inferred.
13. **False-negative risk:** an honestly tagged but scientifically dishonest
   `EXHAUSTIVE` claim passes P05 and is tested at Layer 1.
14. **Layer-1 boundary:** no finite-reduction or cap-honesty theorem is judged.
15. **Repair suggestion:** none.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** registry and token unification suffice.

## `GV-P06` — access provenance declaration

1. **Predicate ID:** `GV-P06`.
2. **Exact input:** field-4 access table, primitive registry/dependency graph,
   and all used claim/route/falsifier PIDs.
3. **Output:** `PASS`; `NONPASS:ACCESS-UNDECLARED`,
   `UNAVAILABLE-DEPENDENCY`, `ACCESS-SOURCE-MISSING`, `TIMING-MISSING`; or
   inconclusive.
4. **Executable rule:** require one access row per used PID; reject any path
   from a used local node to an `UNAVAILABLE` PID; require inherited source
   tuple or declared derived/admin source and availability time.
5. **Descriptor fields:** 4–5, 10, 13, 15–16, 20.
6. **Parent evidence:** exact referenced parent path/hash/field/literal locus;
   semantic access inheritance is not mechanically certified.
7. **Pass certificate:** used-PID/access table and reachability digest.
8. **Fail certificate:** PID, access row/path and exact offending dependency.
9. **Inconclusive:** graph or access enum does not parse.
10. **Symbol-renaming invariant:** yes.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** a legitimate derived observable with unstated
   derivation is rejected.
13. **False-negative risk:** a falsely self-labeled observed primitive can pass
   until Layer 1 compares semantics.
14. **Layer-1 boundary:** hidden-oracle/access realism and parent-semantic
   mismatch remain Layer 1.
15. **Repair suggestion:** none; no access source is proposed.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** finite tags and reachability are
   deterministic.

## `GV-P07` — assumption provenance declaration

1. **Predicate ID:** `GV-P07`.
2. **Exact input:** field-20 assumption table, quantifier domain restrictions,
   primitive effect tags and dependency graph.
3. **Output:** `PASS`; `NONPASS:ASSUMPTION-UNDECLARED`,
   `LOCAL-ASSUMPTION-TAG`, `EFFECT-TAG-MISSING`, `PARENT-LOCUS-MISSING`; or
   inconclusive.
4. **Executable rule:** each explicit `ASSUME/WHERE/RESTRICT` node must have one
   inherited parent tuple; local/admin primitive rows must contain all three
   `EFFECT=NONE` tags; no descriptor-local scientific-assumption row is legal.
5. **Descriptor fields:** 5, 19–20, plus marked restriction spans in 3–22.
6. **Parent evidence:** referenced parent path/hash/field/literal locus only.
7. **Pass certificate:** sorted explicit restriction nodes, assumption rows and
   effect-tag digest.
8. **Fail certificate:** exact explicit restriction/effect row without legal
   provenance.
9. **Inconclusive:** restriction-marker grammar is ambiguous.
10. **Symbol-renaming invariant:** yes.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** a definitional domain clause can be mistaken for
   an explicit restriction if markers are misused.
13. **False-negative risk:** a local definition can semantically encode an
   assumption or instance restriction while declaring `EFFECT=NONE`.
14. **Layer-1 boundary:** honesty and scientific effect of definitions remain
   Layer 1; GV checks only explicit markers/tags.
15. **Repair suggestion:** none.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** explicit markers and exact loci are
   deterministic.

## `GV-P08` — declared dependency-graph acyclicity

1. **Predicate ID:** `GV-P08`.
2. **Exact input:** complete sorted adjacency list, predictor/response sets,
   access labels and node registry.
3. **Output:** `PASS`; `NONPASS:CYCLE`, `RESPONSE-DEPENDENCY`,
   `UNKNOWN-NODE`, `UNAVAILABLE-REACHABLE`; or inconclusive.
4. **Executable rule:** verify node closure; topologically sort; compute finite
   reachability; reject any predictor-to-response path or used-local-to-
   unavailable path.
5. **Descriptor fields:** 4–5, 10, 13, 15–16.
6. **Parent evidence:** none beyond already declared inherited nodes.
7. **Pass certificate:** canonical topological order and reachability digest.
8. **Fail certificate:** deterministic lexicographically first cycle/path.
9. **Inconclusive:** duplicate/conflicting adjacency rows prevent a unique
   graph.
10. **Symbol-renaming invariant:** yes up to graph isomorphism induced by the
    supplied bijection.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** benign mutually recursive mathematical
   definitions are rejected.
13. **False-negative risk:** syntactically acyclic definitions can remain
   semantically circular.
14. **Layer-1 boundary:** deeper response-defined meaning remains Layer 1.
15. **Repair suggestion:** none; only path/cycle is emitted.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** standard finite algorithms plus fixed
   lexicographic tie rule.

## `GV-P09` — single exact claim-form consistency

1. **Predicate ID:** `GV-P09`.
2. **Exact input:** unique field-5 `CLAIM_ID/CLAIM_FORM/prefix`, and every claim
   reference in fields 3, 8–9, 13, 15–18 and 22.
3. **Output:** `PASS`; `NONPASS:MULTIPLE-CLAIMS`, `CLAIM-FORM-MISMATCH`,
   `CLAIM-REFERENCE-MISSING`, `CONSEQUENCE-FORM-MISMATCH`; or inconclusive.
4. **Executable rule:** require exactly one claim ID/form; every listed field
   must cite it; route, falsifier, truth/falsity allocation and permitted local
   output must use the same declared antecedent/consequent objects and form tag.
5. **Descriptor fields:** 3, 5, 8–10, 13, 15–18, 22.
6. **Parent evidence:** none.
7. **Pass certificate:** claim-reference table and normalized form digest.
8. **Fail certificate:** the two conflicting IDs/forms/references and offsets.
9. **Inconclusive:** a claim span cannot be parsed into the frozen finite form
   grammar.
10. **Symbol-renaming invariant:** yes.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** logically equivalent positive/negative
   formulations can be rejected if encoded as two forms.
13. **False-negative risk:** one broad form can hide two scientific programs;
   Layer 1 handles theorem drift/centrality.
14. **Layer-1 boundary:** no truth, coherence-in-mathematics or scientific
   scope judgment beyond declared token identity.
15. **Repair suggestion:** none; no preferred claim is named.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** canonical claim-reference table.

## `GV-P10` — route/falsifier common mechanism reference

1. **Predicate ID:** `GV-P10`.
2. **Exact input:** field-10 mechanism row; route and falsifier concept rows in
   fields 13, 15 and 16.
3. **Output:** `PASS`; `NONPASS:MECHANISM-ID-MISSING`,
   `ROUTE-MECHANISM-MISMATCH`, `FALSIFIER-MECHANISM-MISMATCH`,
   `MECHANISM-PRIMITIVE-MISSING`; or inconclusive.
4. **Executable rule:** require exactly one mechanism ID; both concepts cite
   that exact ID and the unique claim ID; every listed mechanism PID exists.
5. **Descriptor fields:** 5, 10, 13, 15–16.
6. **Parent evidence:** none.
7. **Pass certificate:** three-way ID equality and primitive-reference digest.
8. **Fail certificate:** unequal/missing IDs and offsets.
9. **Inconclusive:** mechanism reference syntax does not parse uniquely.
10. **Symbol-renaming invariant:** yes.
11. **Topic/author/venue/result-removal invariant:** yes.
12. **False-positive risk:** none beyond rigid encoding of a legitimate
   multi-view mechanism.
13. **False-negative risk:** identical IDs can falsely label two scientifically
   different mechanisms.
14. **Layer-1 boundary:** actual same-mechanism integrity remains Layer 1.
15. **Repair suggestion:** none.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** literal ID equality is deterministic.

## `GV-P11` — required parent path/hash/locus existence

1. **Predicate ID:** `GV-P11`.
2. **Exact input:** every inherited primitive/access/assumption source tuple,
   frozen parent bytes/path/hash and parent field boundaries.
3. **Output:** `PASS`; `NONPASS:PARENT-PATH`, `PARENT-HASH`, `PARENT-FIELD`,
   `LITERAL-LOCUS`; or `SYSTEM-BLOCK:PARENT-AUTHORITY` where the frozen parent
   itself mismatches the phase manifest.
4. **Executable rule:** compare path/hash exactly; parse the cited field; require
   the exact normalized literal locus as a contiguous substring of that field.
5. **Descriptor fields:** 2, 4–5, 19–20.
6. **Parent evidence:** the single frozen parent and its phase manifest.
7. **Pass certificate:** source-tuple-to-parent byte-range table.
8. **Fail certificate:** source tuple and absent/mismatched component; authority
   mismatch uses systemic block.
9. **Inconclusive:** parent field boundaries cannot be parsed under the frozen
   parent schema; systemic block rather than pass.
10. **Symbol-renaming invariant:** descriptor-local renaming yes; inherited
    literal tokens must retain their cited parent spelling.
11. **Topic/author/venue/result-removal invariant:** yes; venue/source prestige
    is ignored, but exact authority bytes remain necessary.
12. **False-positive risk:** a semantically equivalent paraphrase is rejected
    as a missing literal locus.
13. **False-negative risk:** literal presence does not prove that the
    descriptor's semantic interpretation/access/assumption is inherited.
14. **Layer-1 boundary:** semantic inheritance and source adequacy remain Layer
    1.
15. **Repair suggestion:** none; no alternative locus is searched or proposed.
16. **Outcome independence:** complete.
17. **Independent reproducibility:** exact path/hash/substring checks are
    deterministic.

## Ledger-wide limits

The ledger intentionally does not include standardness, collision, centrality,
bypass, semantic theorem drift, truth, feasibility, proof promise, novelty,
importance, source prestige, selector quality, expected yield, or whether a
definition is reasonable/natural. If any adopting implementation needs such a
predicate, Q1 fails rather than expanding this ledger.

