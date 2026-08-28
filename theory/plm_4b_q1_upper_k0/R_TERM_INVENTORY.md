# Complete Forward R-Term Inventory

Notation: `H=Delta G_pi`, `h_pi=hat pi-g_pi`,
`r_pi=g_pi-pi0`, `e_pi=hat pi-pi0=h_pi+r_pi`,
`r_m=hat m-m0`, and `F2=sigma(D2)`.

| ID | Exact expression and source | Half / conditioning | Index and centering | Envelope/radius and required bound | Destination / status |
|---|---|---|---|---|---|
| I01 | `P2[u(hat pi-g_pi)]`, treatment LS basic inequality | D2; none | random `h_pi in H`; `E[u|X]=0` | bounded multiplier; uniform localized bound | initial `d_all`; proved |
| I02 | `(P2-P)[r_pi h]` and `P[r_pi h]`, treatment comparator cross term | D2 | `h in H`; fixed `r_pi` | fixed bounded multiplier; `||r_pi||<=b+eps` | `b+t`; proved |
| I03 | `(P2-P)h^2`, treatment LS curvature | D2 | `h in H` | quadratic contraction | U06/initial fit; proved |
| I04 | `P2[epsilon(gamma T+h_mu)]`, joint LS | D2 | joint rational scalar/`Delta G_mu`; centered given `(X,T)` | joint curvature-localized class | U02 sublemma; proved |
| I05 | outcome approximation cross terms in joint LS | D2 | fixed `r_mu`, random joint difference | bounded fixed multiplier plus scalar | `a+s`; proved |
| I06 | `(P2-P)(gamma T+h_mu)^2` | D2 | joint class | joint quadratic contraction | U06/U02; proved |
| R01 | `P2[xi f]` in `P2(Yf)-P(m0f)` | D2 | `f in H`; `E[xi|X]=0` | `|xi|<=C(B0)`; `K(delta_z||f||+delta_z^2)` | comparator; proved |
| R02 | `(P2-P)[m0 f]` | D2 | `f in H`; empirical process centered | fixed bounded multiplier `m0` | comparator; proved |
| R03 | `(P1-P)[m0 f]` | D1; no D2 object needed | `f in H` | same fixed multiplier | comparator/calibration; proved |
| R04 | `(P1-P)f^2` | D1 | `f in H` | quadratic contraction | empirical/population norm; proved |
| R05 | `A(f)=P2(Yf)-P1(m0f)` | D1+D2 | uniform `f in H` | sum R01--R03 | two-sample bridge; proved |
| R06 | `H_pi(m0)=sup_f{|A(f)|-P1f^2}` | both halves | uniform supremum | Young optimization in `||f||2` | U15; proved |
| R07 | `||tilde m-m0||_{n,1}` | D1 X conditional on `F2` | fitted D2 function fixed conditionally | fixed bounded square concentration plus U01/U02 | objective anchor; proved |
| R08 | `tau_n` in `F(hat m)<=F(m0)+tau_n` | deterministic optimization inequality | Borel approximate minimizer | enters `sqrt(tau/lambda)` and `tau` | tolerance; proved |
| R09 | `H_pi(hat m)` from objective comparison | both; deterministic on data | no new stochastic index | R06+R07+R08 | U16; proved |
| R10 | `P1[(m0-hat m)f]` | both halves | `hat m` depends on D2,X1; uniform `f` | objective identity plus R03--R05 | U16 calibration; proved |
| R11 | R10 at `f=hat pi-g_pi` | both; freeze D2 only after uniformization | random represented `h_pi in H` | no pointwise substitution | U17; proved |
| R12 | `P1[u e_pi]` | D1 conditional on `F2` | fitted `e_pi` fixed; centered given X | weighted Hoeffding or H-decomposition | denominator/numerator; proved |
| R13 | `(P1-P)e_pi^2` | D1 conditional on `F2` | `e_pi=h_pi+r_pi` | R04 for `h_pi^2`, fixed-multiplier bound for `r_pi h_pi`, Bernstein for `r_pi^2` | denominator; proved |
| R14 | `P1[r_m u]` | D1 treatment conditional on `F2 vee sigma(X1:n)` | edited coefficients fixed; `E[u_i|X_i]=0` | weighted Hoeffding using `||r_m||_n` | conditional-noise term; proved |
| R15 | `P1[epsilon e_pi]`, `P1[epsilon u]` | D1 outcome conditional on `F2,X1:n,T1:n` | weights fixed; `E[epsilon|X,T]=0` | weighted Hoeffding | `q` and fit tails; proved |
| R16 | `P1(T-hat pi)^2-[v+||e_pi||2^2]` | D1 conditional on `F2` | fixed fitted function | R12--R13 | denominator event; proved |
| R17 | `P1[r_m e_pi]` | both halves | decompose `e_pi=h_pi+r_pi` | R11 for `h_pi`; Cauchy for fixed `r_pi` | `b d_all+y^2`; proved |
| R18 | radii `<t`, `t=0`, `b=0`, `n=1`, `z=cn` | both | no division by budget | use `delta_z>=sqrt(z/n)>0` and class inclusion | boundary closure; proved |

## Forward completeness trace

The treatment and joint D2 objectives generate I01--I06.  Expanding the R
edit objective at comparator `m0(X_1:n)` generates R01--R10 and tolerance
R08.  Its only fitted propensity insertion is R11.  Expanding the residual
denominator gives R12, R13 and R16.  Expanding the R numerator gives R14,
R15 and R17.  R18 closes every branch in which a displayed radius or budget
could vanish.  Hence every algebraic term in the initial fits, R objective,
normalization and calibrated product has a forward locator; no row was added
only by reverse matching to the desired rate.

