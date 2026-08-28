# TB1-S01-C0 Final Decision

## Authority and scope

The C0 protocol was frozen before new source observation. All eight mandatory
full texts, the exact source appendix, the critical GD/SGD source, all 24
frozen queries, and the 16-call citation/metadata budget were audited. No
proof, probe, counterexample search/construction, symbolic/numerical work,
solver, experiment, replacement Object, Idea, or Program was executed.

## Findings

### Source theorem

The source uses zero-initialized, bias-corrected coordinatewise Adam with
denominator `sqrt(vhat_t)+lambda`, a conditionally centered a.s.-bounded-noise
oracle, and the global almost-everywhere Euclidean condition

```text
||H f(x)|| <= L0+Lrho||grad f(x)||^rho,  rho<2.
```

Theorem 4.1 chooses a finite gradient cap with the explicit requirement

```text
G >= (C1 Delta1 Lrho)^(1/(2-rho)),
```

and defines all subsequent hyperparameters from that `G`.

### Exact critical obstruction

The source reverse-PL inequality remains writable at `rho=2`, but its
sublevel inversion does not. For `L2>0`,

```text
zeta(u)=u^2/(9L0+12L2u^2)
```

has a finite ceiling `1/(12L2)`. Appendix Lemma E.5 exposes the stricter
absorption requirement

```text
G^2 >= 6 Delta1(3L0+4L2G^2),
```

which cannot be made true merely by increasing `G` for general frozen
`Delta1,L2`. The first failure precedes the Adam martingale concentration and
is not a surface-level algebraic typo.

### Lineage and inclusion

- The `rho=2` function class is defined, nonempty, and natural. The exact
  companion source is Li--Qian--Tian--Rakhlin--Jadbabaie, NeurIPS 2023,
  Definition 3 and Theorem 5.4.
- Theorem 5.4 is a GD lower bound, not an Adam theorem.
- No verified theorem uses the same source Adam update, the same bounded-noise
  interface, an assumption class containing the full frozen `rho=2` class,
  and the same or stronger high-probability stationarity conclusion.
- Hong--Lin retains `q<2`; `(L0,L1)`, coordinatewise, and `alpha<=1` results
  cover smaller subcritical classes; anisotropic and function-value curvature
  results use incomparable geometry and/or extra structure.
- Absence of a direct collision establishes no novelty or openness.

## Boundary-well-posedness ruling

The frozen TB1-S01 card says to keep “the paper's explicit parameter
restrictions” and change only `rho<2` to `rho=2`. Literal substitution produces
the exponent `1/0`, so the admissible hyperparameter set is not defined.
Likewise, the negative branch's phrase “parameters allowed by the source
theorem” has no critical-exponent referent.

Any of the following would be a prohibited formulation change:

- adding `Delta1 L2<c`;
- supplying an a priori trajectory-gradient bound;
- replacing the source restriction by an existential parameter statement;
- introducing a new self-normalizing tuning rule;
- defining an arbitrary one-sided limit for the exponent.

The audit therefore does not reach theorem truth or falsity. It reaches an
earlier formulation-level terminal.

## Single terminal decision

> `C0-KILL — RHO=2 BOUNDARY NOT WELL-POSED UNDER FROZEN INTERFACE`

This terminal is controlled by the undefined source hyperparameter quantifier,
not by a theorem collision and not by a claim that the critical class is
empty. TB1-S01 loses probe-design eligibility and remains zero-credit history.

## Scientific implications and non-implications

The decision implies:

- no TB1-S01 proof-probe design should be authorized;
- no active theorem-boundary Source Object remains from TB-1;
- Q3/null resumes operational control;
- a future critical-Adam question would require a new formulation, new ID,
  fresh source generation, and fresh collision/consistency gates.

The decision does **not** imply:

- Adam converges or diverges at `rho=2`;
- no well-posed critical-Adam theorem can be formulated;
- the class lacks natural ML or optimization examples;
- the GD lower bound transfers to Adam;
- any audited work is novel, an Idea, a Program, or paper-ready.

## Next PI decision

The only requested next decision is:

> whether to authorize **design only** of a new project-level
> research-source allocation reset after the TB1-S01 C0 kill.

This request does not authorize frontier search, literature retrieval, a new
Source Object, probe, proof, counterexample, experiment, Idea, Program,
abstract, or paper.

