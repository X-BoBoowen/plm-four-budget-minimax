# Complete O Numerator and Structural-Term Ledger

Status: `LINE-COMPLETE; EACH ITEM CHARGED ONCE`.

Use `r=bar s`, `d=d_pi`, `w_z=sqrt(z/n)`,
`ell=sqrt(tau_n/lambda_O)`, and

\[
M_z=C\{d+w_z+w_z^2+(d/r)w_z+\ell\}.
\]

| ID | Exact object | Bound on the common event | Charged destination |
|---|---|---|---|
| N01 | `P_1(epsilon w)` | `C w_z` | influence tail |
| N02 | `P_1[epsilon(hat a-w)]` | `C M_z w_z` by conditional weighted Hoeffding | edit-noise tail |
| N03 | `P_1[(mu0-g_mu)w]` | `C(a w_z+w_z^2)` by conditional Bernstein | approximation influence |
| N04 | `P_1[(mu0-g_mu)(hat a-w)]` | `C(a+w_z)M_z` | approximation/edit product |
| N05 | `P_1[(g_mu-hat mu)hat a]` | `C{x^2+r^2+(x+r)w_z+w_z^2+tau_n}` | calibration |
| S06 | fitted denominator perturbation | `|tilde D_O-D_O|<=B0||e_pi||_n`; included in `M_z` through `||tilde a-a0||_n` | N02/N04 only; not re-added |
| S07 | approximate-minimizer tolerance | `ell` in `M_z`, `tau_n` in N05 | `ell(a+w_z)+ell w_z` and `tau_n` |
| S08 | oracle denominator perturbation | `||a0-u/v||_n<=C(w_z+w_z^2)` | N02/N04 only |
| F09 | normalization-hyperplane failure | `T_{1:n}=0`, probability `<=e^{-p_*n}` | clipped failure mass |
| F10 | oracle denominator event failure | probability `<=C e^{-z}` for `z<=c_On` | all-`z` exceptional event |
| F11 | other M1/common-process failure | probability `<=K e^{-z}` | all-`z` exceptional event |
| F12 | zero/optimization fallback | impossible on the common good event; Borel zero output otherwise | clipped failure mass |
| C13 | final clipping | nonexpansive relative to `beta0 in [-3,3]` | never increases any bound |

Expanding N02 and N04 gives, without suppression,

\[
d w_z+w_z^2+w_z^3+{d\over r}w_z^2+\ell w_z,
\]

and

\[
ad+a w_z+a w_z^2+{ad\over r}w_z+a\ell
+d w_z+w_z^2+w_z^3+{d\over r}w_z^2+\ell w_z.
\]

Thus every required dangerous term has a unique source.  In particular,
neither fitted-denominator error nor `tau_n` is silently counted as an extra
numerator summand.

