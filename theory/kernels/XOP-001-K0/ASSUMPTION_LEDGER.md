# XOP-001-K0 Assumption Ledger

Status: `FROZEN-SCOPE PROOF AUDIT`

The source model is the only model used below. No extra regularity is imported into K1, K3, or K4. K2 is an explicitly conditional obstruction for locally Lipschitz maps.

| ID | Assumption or definition | Used in | Consequence | Not inferred |
|---|---|---|---|---|
| A1 | `n,m` are positive integers and `0<rho<1` | K1–K4 | The Ornstein–Uhlenbeck eigenvalues satisfy `rho^k>0` and decrease strictly with chaos order | No endpoint claim at `rho=0` or `rho=1` |
| A2 | `Z,eta` are independent `N(0,I_n)` and `Z'=rho Z+sqrt(1-rho^2) eta` | K1–K4 | `E[f(Z)g(Z')]=<f,T_rho g>` whenever the terms are square-integrable | No finite-sample or empirical statement |
| A3 | `h:R^n->R^m` is Borel measurable and `h#gamma_n=gamma_m` | K1, K3, K4 | The coordinates `h_i` are centered, have unit `L2(gamma_n)` norm, and are pairwise orthogonal | No continuity, differentiability, injectivity, or neural realizability |
| A4 | `L_rho(h)=E||h(Z')-h(Z)||^2` and `C_rho(h)=sum_i<h_i,T_rho h_i>` | K1–K4 | `L_rho(h)=2m-2C_rho(h)` | No change of objective |
| A5 | In K2 only, `h` is locally Lipschitz | K2 | Each compact ball has a finite Lipschitz constant; its image has Hausdorff dimension at most `n` | Continuity alone is not promoted to local Lipschitzness |
| A6 | Binary expansions use the non-terminating convention off the dyadic null set and a fixed convention on it | K3, falsifier | Digit subsequences define Borel maps and preserve the intended law | No pointwise regularity at dyadic boundaries |
| A7 | Equality and limit statements are interpreted modulo `gamma_n`-null sets | K1–K4 | `L2` identities yield almost-sure representatives where needed | No everywhere equality |

## Scope exclusions

The audit does not assume approximate Gaussianity, decoder regularity, architectural constraints, finite precision, finite samples, an invertible representation, a density for `h(Z)` beyond the exact pushforward, or access to a hidden inverse. Those would change the source problem.

