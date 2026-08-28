# R4-O01 Targeted Exact-Object Collision Update

**Scope:** only persistent second-moment quantization, mantissa/precision versus
horizon and long-horizon stationarity.  This is not the post-signal S1 audit.

## 1. Tang--Li--Zou theorem-locus recheck

The March 2026 full text of *A Convergence Analysis of Adaptive Optimizers under
Floating-point Quantization* was inspected at Assumption 3.1, Algorithms 1--2,
Theorem 4.5 and its displayed specialization.  It assumes a relative-error
envelope, quantizes weights, gradients and both moment states, and gives an
expected random-iterate stationarity **upper** bound for a smooth stochastic
objective.  Its displayed rate chooses horizon-dependent
`eta=Theta(T^-1/2)` and `1-beta_2=Theta(T^-1)` with
`q_G,q_M=O(T^-1)` and `q_W,q_V=O(T^-2)`.  It neither isolates second-moment
storage nor proves a necessity/lower result on a fixed finite instance.
[Primary PDF](https://arxiv.org/pdf/2510.21314)

## 2. Gupta et al. theorem-locus recheck

The full text of *Effective Quantization of Muon Optimizer States* was inspected
at Definition 1 and Theorem 1.  It compares one Adam/AdamW update with and
without 8-bit blockwise **linear integer** quantization of both moments and
lower-bounds expected squared update discrepancy under a gradient-coordinate
mass condition.  The divergence is with the numerical stabilizer tending to
zero; there is no horizon/precision schedule, least-squares trajectory or
aggregate-gradient stationarity conclusion.
[Primary PDF](https://arxiv.org/pdf/2509.23106)

## 3. Current-result check

Exact formulation searches through 9 August 2026 did not return a primary
result having all of: state-only second-moment mantissa rounding, fixed positive
`epsilon`, unbounded exponent, fixed `1/t` schedule, a fixed finite-sum
least-squares instance, a precision--horizon converse and a long-horizon `S_T`
lower bound.  This is a qualified search result, not mathematical or priority
evidence.

The July 2026 revision of Benedek--Koren--Fried's *Gefen* was inspected as the
closest new optimizer-state item after intake.  It shares second moments within
learned blocks and quantizes the **first** moment; its theorems justify
Hessian-aligned sharing rather than mantissa necessity or stationarity lower
bounds.  [Primary PDF](https://arxiv.org/pdf/2606.13894)

## 4. Ten-field comparison

| Field | Frozen R4-O01 | Tang--Li--Zou, Thm. 4.5 | Gupta et al., Thm. 1 | Gefen, Thms. 4.1--4.2 |
|---|---|---|---|---|
| Objective | fixed rational cyclic least squares, `d<=2,m<=4` | smooth stochastic nonconvex expectation | one supplied gradient/state vector; LLM experiments | neural-network loss and MSE structural examples |
| Optimizer recursion | bias-corrected AdamW, `eta/(t+t0)`, fixed rational parameters | analytical quantized Adam; theorem-specific schedule and `beta_2` | one Adam step; AdamW decay cancels | modified AdamW with block-shared second moments |
| Rounded components | persistent second moment only | weights, gradients, first and second moments | first and second moments | first moment quantized; second moment shared |
| Quantizer | binary round-to-nearest mantissa, ties-to-even | any relative-error FP operator under Assumption 3.1 | max-scaled 8-bit blockwise linear integer quantizer | learned histogram codebook for first moment |
| Exponent/underflow | unbounded exponent; no under/overflow/clipping | unchanged sign/exponent and no under/overflow | integer scale; no matching mantissa/exponent model | not the frozen FP-state model |
| Precision--horizon quantifier | every `M(T)=o(log T)` on one fixed instance | sufficient errors shrinking as powers of `T`; optimizer parameters depend on `T` | fixed 8-bit, one step | fixed compression, no converse |
| Convergence target | deterministic aggregate-gradient `S_T` | expected norm at a random iterate | expected squared one-step update discrepancy | gradient-ratio structure plus empirical loss |
| Upper/lower | desired necessity lower versus same-instance FP upper | achievability upper | local distortion lower | structural bounds/algorithm motivation |
| Finite instance | explicit constant-size rational member | arbitrary-dimensional stochastic objective | dimension-dependent gradient distribution/event | network parameters/blocks |
| Theorem locus | candidate Sections A--C | Assumption 3.1; Algorithms 1--2; Theorem 4.5 | Definition 1; Theorem 1 | Theorems 4.1--4.2; Algorithm 1 |

## 5. Collision verdict

`NO EXACT COLLISION — QUALIFIED, DENSE NEIGHBORHOOD`.

Tang--Li--Zou occupy sufficient convergence under different recursion and
parameter quantifiers; Gupta et al. occupy one-step distortion under a
different quantizer/target; Gefen occupies state-compression design.  None
covers the positive claim or supplies the required all-class falsifier.
