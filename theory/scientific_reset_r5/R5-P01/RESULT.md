# R5-P01 Probe Result

**Disposition:** `POSITIVE EXACT KERNEL; POST-SIGNAL KILL BY DIRECT/EQUIVALENT CURRENT COLLISION`  
**Evidence class:** `EXACT` for the frozen kernel.

## B1 analytic certificate

For one coordinate with phase fraction `a/q`, a positive integer `r` is a
period exactly when `q | ar`. Write `g=gcd(|a|,q)`. Since `a/g` and `q/g` are
coprime, this is equivalent to `(q/g) | r`; hence the least component period is
`q/g`. A common period must be divisible by every reduced component period,
so their LCM is a period and is the least one. This proves the immutable B1
statement, including `a=0`, whose component period is one.

The exact validator checked six tuples, including zero and negative
frequencies, and 48 rational phase states. Every predicted common period was
minimal; no counterexample was produced. This enumeration is corroboration,
not the reason the universal rational statement holds.

## B2 analytic certificate

At positions `p` and `p+Q`, B1 gives identical PE. Equal non-payload content
and a shared key map therefore give equal logits and equal attention weights,
say `w`. On a two-candidate normalized pair `w=1/2`. Payloads `(0,1)` and
`(1,0)` both yield attention value `1/2`; every deterministic head therefore
returns the same prediction on two examples whose correct labels are opposite.
At least one is wrong, giving paired average 0--1 error at least `1/2`. The
validator's exact swap residual was zero.

For the positive direction, write target logit `s_*` and distractors `s_i`.
If `s_*-s_i≥δ_L`, then

`α_* = 1/[1+Σ_i exp(β(s_i-s_*))]
      ≥ 1/[1+(L-1)exp(-βδ_L)]`.

At zero margin this is exactly `1/L`, checked for `L=2,3,7`.

## Falsifier outcome

No legal rational-period, minimality, swap, or zero-margin witness contradicted
the theorem. This non-hit is not positive evidence; the analytic identities are.

## Post-signal collision verdict

The targeted audit found 2026 primary work *RoPE Distinguishes Neither
Positions Nor Tokens in Long Contexts, Provably*, whose theorem-level search
record states that positional aliasing is inevitable and proves attention-score
invariance under moving or replacing tokens. It also found *Rotary Positional
Embeddings as Phase Modulation*, which derives an explicit aliasing bound.
Although R5-P01 uses a rational additive sinusoidal microcosm rather than RoPE,
its proposed paper message—periodic phase aliasing causes long-context
indistinguishability—is no longer a distinct contribution. The exact kernel is
preserved as a correct zero-allocation result; the Program is killed rather than
repaired.

