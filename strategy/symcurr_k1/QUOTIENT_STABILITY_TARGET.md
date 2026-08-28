# SYMCURR-K1 quotient-stability target

**Frozen:** `2026-08-12T14:59:54.1231063+08:00`.

**Candidate structural kernel — ASPIRATIONAL / UNPROVED / NOT
NOVELTY-AUDITED.**

## G1--G3 correction obligations

1. Prove or refute exact invariance of `C_+` under every common strict-gate
   sample update, with residual
   `r_i=(sum_j c_j^2) a [h^T u_i]_+ - y_i`, exact preservation of every
   `c_j`, and explicit handling of normalization redundancy.
2. Prove or refute that all nonzero dataset contribution vectors on `C_+` are
   proportional modulo neuron permutation and positive-homogeneous
   reparameterization.
3. At `c_j=1`, compute dimension and codimension; decide whether every K0
   standard-block vector `q` is exactly tangent to `C_+`; construct a
   well-defined quotient/normal action on
   `R^{d+2}/span{q}` only if tangency holds; audit semisimplicity, Jordan
   chains, and tangent--normal coupling without mechanically deleting `(t-1)`.

Failure of any essential G1--G3 statement forces the negative terminal.

## Unique positive route

Using only the frozen K0 candidates, certify two noncyclic curricula and one
common full-dimensional initialization tube such that:

- the bad curriculum has a strict positive-risk periodic family inside
  `C_+`, contracting base dynamics on each fixed-ratio leaf and quotient-normal
  directions, with no normal Jordan drift;
- an explicit open tube is forward controlled and converges normally to that
  family with positive volume in `[-4,4]^{m(d+2)}`;
- the good curriculum escapes from the same tube or a predeclared explicit
  positive-volume subbox, undergoes neuron-specific native ReLU gate splitting,
  develops nonproportional contribution vectors modulo permutation, and at an
  explicit finite epoch has empirical risk lower by `Delta>0`;
- a matched fixed-gate polynomial control cannot reproduce the complete
  quotient-stability, gate-split, specialization, and risk chain.

If only finite-time specialization and risk lift are certified, the sole
remaining central bridge must be long-run specialization persistence.  Any
second independent bridge precludes a positive terminal.

## Required certificate fields

Cycle residual; all gate margins; tangent block; full transverse block; exact
unit direction; quotient construction; quotient multipliers; Jordan status;
positive empirical risk; base/leaf convergence; normal contraction; tube
radius and volume; common-subbox definition; finite escape epoch; native gate
split; functional nonproportionality; risk gap; and fixed-gate comparison.
