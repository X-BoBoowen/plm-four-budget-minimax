# Global Upper Proof Status

## Components that pass

1. `V<=W<=4V` and therefore `W asy X`.
2. The public O/R selector attains at most `2W`.
3. The radius fallback has risk at most a universal multiple of `L_star`.
4. The Appendix-to-HCS bridge is exact and adds only `O(q)`.
5. Initial-fit rates follow under the declared source-compatible measurable
   optimization convention.
6. Theorem 3.1's displayed statements reduce O and R to `q+T_mu` and
   `q+T_pi`.
7. The tail and minimax transformations are valid once the branch oracle
   inequality is valid.
8. A/D are never executed.

## Conditional global theorem

If the frozen O and R objectives satisfy their Layer-I oracle inequalities
with the exact public radii and constants, then

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
E|\widehat\beta-\beta(P)|
\le C\{q+T_{sel}\}
\le C\{q+W\}
\le C\{q+X\}=CL_\star.
\tag{1}
\]

The same conclusion follows conditionally from the statement of TAME Theorem
3.1. No Appendix A or D estimator appears in (1).

## Missing antecedent

The independent O and R documents derive every structural identity but do
not certify the frozen numerical initial-error constants and all
separate-reference-class empirical-process constants. The public source does
not provide the generic proof that would fill this exact gap.

Therefore (1) is not an unconditional R2 theorem.

## Verdict

`GLOBAL TAME-ONLY UPPER IS VALID CONDITIONAL ON THE UNPROVED GENERIC SOURCE ORACLE INEQUALITY; THE INDEPENDENT RESTRICTED PROOF IS INCOMPLETE`.

