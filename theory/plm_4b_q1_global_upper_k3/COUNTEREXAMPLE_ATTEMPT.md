# Single Adversarial Falsifier

## Method

The one registered falsifier first attacked each implication analytically and then used exact rational arithmetic on all `17^4=83,521` denominator-16 budget points as a transcription check for the selector and envelope algebra. A grid non-hit is not treated as proof.

## Ten attacks

1. **Partition gap/overlap.** The complementary ordered predicates and safe/unsafe predicates leave no Boolean assignment uncovered and no pair simultaneously true. No witness exists.
2. **Tie `x=y`.** The exact rule uses `x<=y`; all ties go uniquely to O. The rational scan included 3,281 ties.
3. **Safe equality.** The weak safe tests include equality and the strict unsafe tests exclude it. No overlap occurs.
4. **Zero budgets.** Polynomial proofs remain valid at zero. At `a=s=b=t=0`, the rule is O-side; if safe, the O certificate applies, and if unsafe, the fallback proof applies. The scan included 17,985 points with a requested zero boundary.
5. **`h_n` threshold.** The suggested inference `h<=delta` and `s+C_rad h>eta` implies `s>delta` is not logically valid. For example, in normalized constants `C_rad=eta=1`, `n=4` has `h_4<1=delta`, and `s=1/2` is unsafe while `s<=delta`. This attacks only that shortcut. The corrected exhaustive split at `delta/2` proves the same frozen target without changing the estimator or its eligibility threshold.
6. **Unsafe with `q+X -> 0`.** The repaired proof rules this out: `h>delta/2` forces `q>delta^2/8`; otherwise unsafe forces `s>eta/2` or `t>eta/2`, and public ordering forces an `X` term of at least `eta^2/16`.
7. **Selected TAME envelope much larger than `W`.** Analytically `T_selected<=2W`. The exact grid reaches ratio `2`, so the constant is not an artifact of loose numerical tolerance.
8. **Unbounded `W/X`.** The analytic chain gives `W<=24X`, including `X=0`; the exact scan found no violation of its component inequalities.
9. **Active cap or small `n`.** There is no hidden cap or small-`n` branch. `n` enters only through public `h`; the log/fallback proof covers every `n>=1`.
10. **Per-pair/Q1 incompatibility.** Q1 expressly places the estimator infimum inside the outer class-pair supremum. The construction is separately Borel for each fixed public `Gamma`, exactly matching that order.

## Exact diagnostic

The exact scan checked `T_selected<=2W`, `V<=W<=4V`, `X<=5V`, `V<=6X`, and the zero-envelope implications. It found zero violations. Complete output is in `validation/plm_4b_q1_global_upper_k3/outputs/exact_rational_falsifier.txt`.

## Verdict

No counterexample to the frozen selector, fallback target, envelope comparison, or Q1 lift was certified. One invalid intermediate shortcut was exposed and replaced by a valid proof subdivision that leaves every frozen scientific object unchanged.

