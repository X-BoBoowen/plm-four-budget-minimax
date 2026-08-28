# R2 Source-Statement Map

## Field map

| Frozen R2 field | Primary-source field | Relation | Proof obligation |
|---|---|---|---|
| `2n` split | TAME Algorithm 1 and Appendix A.2 | exact | preserve conditional independence |
| bounded PLM | TAME Condition 2.1; Appendix A.1 | Appendix observables imply a larger fixed residual constant | carry one universal `c` |
| `G_mu,G_pi` | Appendix tailored black-box models; TAME `G0` | exact after selecting the corresponding public witness | measurability convention |
| initial fits | TAME (3.4) | objective-value approximate rather than exact argmin | absorb `n^-8` tolerance |
| repaired radii | TAME Definition 2/HCS | stronger declared upper radius | prove Appendix-to-HCS bridge |
| O objective | Algorithm 1 lines 2--5 | exact except approximate weight minimization | objective tolerance proof |
| R objective | Algorithm 1 lines 6--9 | exact except approximate weight minimization | objective tolerance proof |
| branch | TAME (3.6) | same total-budget ordering, but R2 includes a radius fallback | selector/fallback proof |
| tuning | Theorem 3.1: `lambda asy (delta_stoc/delta)^2` | R2 fixes the ratio using public error upper radii | Layer I must certify constants |
| output loss | Theorem 3.1 is high-probability deviation from `hat_phi_PLM` | weaker than expected absolute risk | tail integration and influence mean |
| global budget cube | Theorem 3.1 requires small reference radius | R2 adds constant fallback | positive lower bound in `L_star` |

## Layer-S O substitution

On the frozen O cell, `G0=G_mu`, `hat_mu in G_mu`, the HCS radius is
`bar_s`, and the initial-fit event gives `||hat_pi-pi0||_2<=d_pi`. Theorem
3.1(O), if applicable to the frozen tuning, gives for a near-best
`g_mu in G_mu`

\[
|\widehat\beta_O-\beta_0-\widehat\phi_{PLM}|
\lesssim a d_\pi+\|g_\mu-\widehat\mu\|_2^2+\bar s^2
+\sqrt{z/n}\{d_\pi+a+(1+\lambda_O)\sqrt{z/n}\}.
\]

Because `x<=y`, the frozen definition of `d_pi` and
`bar_s=4(s vee h_n)` imply

\[
a d_\pi\lesssim ay+x^2+h_n^2,
\]

and the initial-fit bound gives
`||g_mu-hat_mu||_2^2 <= C(x^2+h_n^2)`. Hence the deterministic part is
`O(T_mu+q)`.

## Layer-S R substitution

On the frozen R cell, `G0=G_pi`, `hat_pi in G_pi`, and the initial-fit event
gives total error at most `d_all`. Theorem 3.1(R) gives

\[
|\widehat\beta_R-\beta_0-\widehat\phi_{PLM}|
\lesssim b d_{all}+\|g_\pi-\widehat\pi\|_2^2
+(\bar t+\|\widehat\pi-\pi_0\|_2)^2
+\sqrt{z/n}\{d_{all}+b+(1+\lambda_R)\sqrt{z/n}\}.
\]

Since `y<x`, the frozen `d_all` satisfies

\[
b d_{all}\lesssim bx+y^2+h_n^2,
\]

and both squared terms are `O(y^2+h_n^2)`. Thus the deterministic part is
`O(T_pi+q)`.

## Statement-level verdict

Subject to the exact Theorem 3.1 statement, the source-compatible
measurability convention, and a valid approximate-weight extension, the
frozen R2 O/R cells reduce to `q+T_mu` and `q+T_pi`. This is Layer S only.

