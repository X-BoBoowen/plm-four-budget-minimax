# TB1-S01-C0 Source-Theorem Reconstruction

**Source:** Haochuan Li, Alexander Rakhlin, and Ali Jadbabaie,
*Convergence of Adam Under Relaxed Assumptions*, NeurIPS 2023, official
proceedings version, Assumptions 1--3 and Theorem 4.1.  The arXiv lineage is
`2304.13972v3`; the proceedings DOI is `10.52202/075280-2272`.

**Audit status:** source transcription only.  No `rho=2` theorem, proof,
counterexample, or probe is asserted or attempted here.

## 1. Exact algorithmic interface

The paper uses the symbols `beta`, `beta_sq`, `eta`, and `lambda`.  Its
`beta` and `beta_sq` are the *new-sample weights*, so the conventional Adam
decay parameters are `beta_1=1-beta` and `beta_2=1-beta_sq`.

For `t=1,...,T`, with fresh stochastic sample `xi_t`,

```text
m_0 = 0, v_0 = 0, x_1 = x_init,
m_t = (1-beta)m_{t-1} + beta grad f(x_t,xi_t),
v_t = (1-beta_sq)v_{t-1} + beta_sq [grad f(x_t,xi_t)]^2,
mhat_t = m_t/[1-(1-beta)^t],
vhat_t = v_t/[1-(1-beta_sq)^t],
x_{t+1} = x_t - eta mhat_t/(sqrt(vhat_t)+lambda),
```

where square, square root, division, and multiplication in the final update
are coordinatewise.  `lambda>0` is the denominator stabilizer corresponding
to the usual Adam epsilon.  Proposition E.1 rewrites the bias-corrected
recursions using

```text
alpha_t    = beta/[1-(1-beta)^t],
alpha_sq_t = beta_sq/[1-(1-beta_sq)^t].
```

The displayed theorem permits `0 <= beta_sq <= 1` and an upper bound on
`beta`; however, the literal bias correction is undefined at `beta_sq=0`,
and `T` is undefined at `beta=0`.  The operationally coherent reading is
therefore positive weights at these endpoints (with an integer rounding of
the displayed horizon).  This source endpoint issue is independent of the
critical-exponent issue and is not repaired in this audit.

The parameters are fixed for the stated finite horizon after the target
accuracy and problem constants are supplied; they are not per-iteration
schedules.  They may depend on the target `epsilon`, confidence `delta`,
initial gap, noise bound, smoothness constants, and stabilizer through the
formulas below.

## 2. Objective and oracle assumptions

### Assumption 1

`f` is differentiable and closed on an open domain `dom(f) subset R^d`, and

```text
f_* := inf_x f(x) > -infinity.
```

Closedness means every sublevel set is closed; for a continuous function on
an open domain it prevents finite-value escape at the domain boundary.

### Definition 3.2 and Assumption 2

At almost every point of the open domain, in Euclidean/spectral norm,

```text
||grad^2 f(x)||_op <= L_0 + L_rho ||grad f(x)||_2^rho,
0 <= rho < 2,
L_0,L_rho >= 0.
```

The quantifier is global over the domain (almost everywhere for the Hessian),
not a trajectory-only or coordinatewise condition.  There is no explicit
polynomial dependence on dimension in the definition or Theorem 4.1.

### Assumption 3

Writing `E_{t-1}` for conditional expectation given the past samples,

```text
E_{t-1}[grad f(x_t,xi_t)] = grad f(x_t),
||grad f(x_t,xi_t)-grad f(x_t)||_2 <= sigma  almost surely.
```

This is a trajectory-conditional, centered, almost-sure bounded-noise oracle.
The deterministic case `sigma=0` is included.  Theorem 4.2 treats a separate
sub-Gaussian assumption and is not the frozen TB1-S01 theorem.

## 3. Theorem 4.1 with all material quantifiers

Let

```text
Delta_1 = f(x_1)-f_*,
iota    = log(1/delta),        0<delta<1.
```

For a chosen finite `G>0`, define

```text
r = min{1/[5 L_rho G^(rho-1)],
        1/[5 (L_0^(rho-1)L_rho)^(1/rho)]},
L = 3L_0 + 4L_rho G^rho.
```

Degenerate zero-constant cases require the usual limiting conventions.  With
large numerical constants `C_1,C_2` and small numerical constants `c_1,c_2`,
Theorem 4.1 requires

```text
G >= max{2lambda,
         2sigma,
         sqrt(C_1 Delta_1 L_0),
         (C_1 Delta_1 L_rho)^(1/(2-rho))},

0 <= beta_sq <= 1,
beta <= min{1, c_1 lambda epsilon^2/(sigma^2 G sqrt(iota))},

eta <= c_2 min{r lambda/G,
               sigma lambda beta/(L G sqrt(iota)),
               lambda^(3/2) beta/(L sqrt(G))},

T = max{1/beta^2, C_2 Delta_1 G/(eta epsilon^2)}.
```

The paper's zero-noise formulas need a limiting/degenerate reading because
`sigma` occurs in both numerator and denominator.  This does not affect the
present exponent audit.

Then, with probability at least `1-delta`, simultaneously

```text
||grad f(x_t)|| <= G                 for every 1<=t<=T,
(1/T) sum_{t=1}^T ||grad f(x_t)||^2 <= epsilon^2.
```

The authors summarize `beta,eta=O(epsilon^2)` and the leading stochastic-
gradient complexity as `O(epsilon^-4)`, suppressing problem constants.  The
bound is dimension-free in the stated Euclidean formulation and has an
unfavorable `lambda^-2` dependence.

## 4. What the learner must know

For `rho<2`, `G` is a design constant bounded explicitly using
`lambda,sigma,L_0,L_rho,Delta_1`; it is not an oracle report of the realized
maximum gradient.  Nevertheless, the theorem presumes enough problem
knowledge to choose `G` and hence `r,L,beta,eta,T`.  In particular it is not
a parameter-free theorem.

At `rho=2`, the displayed lower bound on `G` contains the undefined real
exponent `1/(2-rho)=1/0`.  Therefore the frozen instruction to keep the
paper's explicit parameter restrictions while changing only `rho<2` to
`rho=2` does not specify an admissible parameter set.  Replacing that clause
by an existential finite `G`, a trajectory-gradient input, a small-initial-gap
condition, or a new self-normalizing rule would be a new theorem formulation,
not a literal boundary specialization.

## 5. Source-semantics verdict

- The `rho=2` **function class** is mathematically defined, nonempty, and
  natural.
- The **frozen Theorem-4.1 parameter quantifiers** do not extend by direct
  substitution to `rho=2`.
- The source does not secretly use an observed trajectory maximum when
  `rho<2`; the failure is that its explicit surrogate ceases to be defined at
  the boundary.
- This semantic defect does not prove that source-form Adam cannot converge
  on some or all critical instances.  It prevents TB1-S01, as frozen, from
  stating one determinate theorem to prove or falsify.

