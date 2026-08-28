# TTA-ENTROPY-N0 Exact Eight-Atom Reconstruction

**Status:** `EXACT FINITE POPULATION OBJECT — ZERO CREDIT — NOT A PROOF OF PAPER ELIGIBILITY`  
**Historical constraint:** this instantiates the R4 description with exact
target group masses; it does not repair or revive `R4-C03`.

## 1. Atoms, logits, and predictor

Let

`X={x_{q,j}: q in {4/5,1/5,3/5,2/5}, j in {1,2}}`.

The subtype index is an observable covariate identity. Put

`a=log 4`, `b=log(3/2)`,

and define `z(x_{4/5,j})=a`, `z(x_{1/5,j})=-a`,
`z(x_{3/5,j})=b`, and `z(x_{2/5,j})=-b`. The fixed scalar
classifier family is `f_theta(x)=sigma(theta z(x))`; at `theta=1` its
probabilities are exactly `4/5,1/5,3/5,2/5`. Both subtypes in a prediction
group therefore have identical logit, prediction, entropy, and scalar entropy
gradient.

## 2. Source and target covariate laws

Every atom has source mass `1/8`. The exact target masses are:

| atom | `P_S(X=x)` | `P_T(X=x)` | density ratio `P_T/P_S` |
|---|---:|---:|---:|
| `x_{4/5,1}` | `1/8` | `3/32` | `3/4` |
| `x_{4/5,2}` | `1/8` | `1/32` | `1/4` |
| `x_{1/5,1}` | `1/8` | `3/32` | `3/4` |
| `x_{1/5,2}` | `1/8` | `1/32` | `1/4` |
| `x_{3/5,1}` | `1/8` | `9/32` | `9/4` |
| `x_{3/5,2}` | `1/8` | `3/32` | `3/4` |
| `x_{2/5,1}` | `1/8` | `9/32` | `9/4` |
| `x_{2/5,2}` | `1/8` | `3/32` | `3/4` |

Thus the low-entropy prediction groups have target mass `1/8` each and the
high-entropy groups mass `3/8` each. Inside every group, subtype masses have
ratio `3:1`. All masses are positive and their sum is
`(3+1+3+1+9+3+9+3)/32=1`.

## 3. Two label worlds and pure covariate shift

For each world, the table defines `r_W(x)=P_W(Y=1|X=x)` on both source and
target. Hence `P_T(Y|X)=P_S(Y|X)` exactly within each world.

| prediction `q` | World A `(r(x_{q,1}),r(x_{q,2}))` | World B `(r(x_{q,1}),r(x_{q,2}))` |
|---:|---|---|
| `4/5` | `(1,3/5)` | `(3/5,1)` |
| `1/5` | `(0,2/5)` | `(2/5,0)` |
| `3/5` | `(1,1/5)` | `(1/5,1)` |
| `2/5` | `(0,4/5)` | `(4/5,0)` |

Every conditional lies in `[0,1]`. Labels may be Bernoulli-random at atoms
with nonintegral conditional; there is no algorithmic randomization or
approximation.

## 4. Exact source calibration

Because source subtype masses are equal inside every group,

`E_S[Y|f_1(X)=q]=(r(x_{q,1})+r(x_{q,2}))/2=q`

in both worlds. Explicitly the four averages are
`(1+3/5)/2=4/5`, `(0+2/5)/2=1/5`,
`(1+1/5)/2=3/5`, and `(0+4/5)/2=2/5`; swapping the two entries does not
change them. The population calibration error is exactly zero.

## 5. Identical frozen observations

In both worlds,

`Law_S(Q)=1/4(delta_{4/5}+delta_{1/5}+delta_{3/5}+delta_{2/5})`

and

`Law_T(Q)=1/8(delta_{4/5}+delta_{1/5}) + 3/8(delta_{3/5}+delta_{2/5})`.

Writing `H_L=h(4/5)=h(1/5)` and `H_H=h(3/5)=h(2/5)`, with
`H_L<H_H`, gives

`Law_S(h(Q))=1/2 delta_{H_L}+1/2 delta_{H_H}`,

`Law_T(h(Q))=1/4 delta_{H_L}+3/4 delta_{H_H}`.

The predictor, update rule, source prediction/calibration summary, target
prediction law, and target entropy law are identical across worlds. The full
labeled source laws are not identical: for example
`P_A(Y=1|x_{4/5,1})=1` but `P_B(Y=1|x_{4/5,1})=3/5`. An interface retaining
atom-indexed source labels can therefore distinguish the worlds.

## 6. Exact entropy-quantile-matching update

Freeze the monotone source/target entropy-quantile coupling at `theta=1` and a
squared transport surrogate. The matched masses agree except that target mass
`1/4` at `H_H` is assigned to source mass at `H_L`. Up to terms whose value and
first derivative vanish at `theta=1`, the update objective is

`L_U(theta)=1/4 [h(sigma(theta b))-H_L]^2`.

Since

`d/dtheta h(sigma(theta b))|_{theta=1}=-(6/25)b^2`,

the gradient-descent direction is

`v=-L_U'(1)=(3/25)(H_H-H_L)b^2>0`.

The one-step rule is `U_eta: theta -> theta+eta v` for a declared
`eta>0`. It depends only on the common prediction/entropy laws and is exactly
the same in Worlds A and B. The construction makes no claim about every POEM
implementation or every entropy-minimization update.

## 7. Target cross-entropy directional derivative

For binary cross-entropy and an atom with conditional label probability `r`,

`d/dtheta CE(r,sigma(theta z))|_{theta=1}=(q-r)z`.

Under the target `3:1` subtype weights, the within-group averages in World A
are `-a/10,-a/10,-b/5,-b/5`; in World B they are their positives. Weighting
by target group masses yields

`R'_{T,A}(1)=-a/40-3b/20<0`,

`R'_{T,B}(1)=+a/40+3b/20>0`.

Because `v>0`, the same update has
`Delta_dot(A)=v R'_{T,A}(1)<0` and
`Delta_dot(B)=v R'_{T,B}(1)>0`. By continuity, sufficiently small positive
steps retain opposite finite-step cross-entropy signs, although the audit uses
the exact directional statement and does not claim a sharp step interval.

## 8. Boundaries

- Infinite data reveals the frozen summaries exactly but leaves the two worlds
  equivalent under `O_1/O_2`.
- At any finite sample size, observing only source `(Q,Y)` pairs and target
  `Q`/entropy also has exactly the same law in both worlds.
- Full source `(X,Y)` data breaks equivalence; full source plus target `X`
  identifies the subtype reweighting under covariate shift.
- For `theta>0`, the predicted classes do not change, so local zero-one risk is
  constant. The sign reversal is a cross-entropy-risk result, not a zero-one
  classification-risk result.
- All weights and conditionals are rational; the only transcendental constants
  are exact logarithms. No floating point, solver, enumeration, or symbolic
  engine was used.

