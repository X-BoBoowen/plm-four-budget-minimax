# Upper Proof Obligation Ledger

Status: `COMPLETE OBLIGATION INVENTORY — PROOF EXECUTION STOPPED BY TERMINAL D`.

Common probability target, had execution remained authorized: for each
`1<=z<=n`, a primitive event with failure at most `C exp(-z)` plus any
explicit small-radius failure, followed by tail integration.  `D1` and `D2`
denote the independent halves.  `Delta G` denotes a represented difference
class.  No row below is marked proved.

| ID | Exact required statement | Conditioning / indexed class | Random versus fixed objects | Assumptions | Downstream | Possible counterexample | Dependencies | Status |
|---|---|---|---|---|---|---|---|---|
| U01 | approximate LS gives `||hat pi-pi0||_2 <= C(b+t+bar t+rho)` | none; `Delta G_pi` on D2 | `hat pi` random; near-best `g_pi` fixed in proof | boundedness, all-radii pi, M1 | O/R radii | nonattainment or missing fixed-comparator process | U05-U08 | NOT EXECUTED |
| U02 | joint LS gives `|hat beta-beta0|+||hat mu-mu0||_2 <= C(a+s+bar s+rho)` | none; joint scalar/function class on D2 | fit random; `g_mu` fixed | boundedness, all-radii mu, M1 | both routes | joint process not controlled | U03-U08 | NOT EXECUTED |
| U03 | `P(gamma T+f)^2 >= c(gamma^2+||f||_2^2)` | population; scalar x function | `gamma,f` generic | `E[u|X]=0`, constant `v`, envelopes | U02/U04 | cancellation by `gamma pi0+f` | none | NOT EXECUTED |
| U04 | localized complexity/deviation for `{gamma T+f}` follows without convexity/star shape | D2; rational gamma and `Delta G_mu` | indexed class random only through sample | U03, bounded T, all-radii mu | U02 | scalar shells fail to align with f-shells | U03,U05,U06 | NOT EXECUTED |
| U05 | every required centered multiplier has explicit level-z bound | each half; `Delta G_mu/pi` and joint class | empirical process random; index deterministic | bounded residuals, all-radii | U01,U02,U09,U15,U18 | multiplier not conditionally centered | U08 | NOT EXECUTED |
| U06 | every required quadratic process has relative-plus-radius bound | each half; same classes | empirical process random | bounded envelope, contraction | U01-U04,U18 | no radius control for joint class | U04,U08 | NOT EXECUTED |
| U07 | fixed approximation errors have Bernstein bounds including cross products | each half; fixed near-best comparators | comparator fixed, sample random | boundedness, approximation L2 | all fits/routes | comparator selected data-dependently | U08 | NOT EXECUTED |
| U08 | conditional versions remain valid under the exact sigma-field and admit random-index substitution only after uniformization | D2, then D1 conditional on D2 / D2+X1:n | fits random but frozen conditionally | split independence, M1 | U01-U20 | conditioning includes the response being bounded | U05-U07 | NOT EXECUTED |
| U09 | O raw denominator and normalized oracle vector exist with denominator >=v-/2 | D1 conditional on D2 | `hat pi` fixed conditionally; D1 random | U01,U05-U08 | U10-U14 | denominator deviation uncontrolled | U01,U05-U08 | NOT EXECUTED |
| U10 | `a0=u/P1(Tu)` is feasible and `H_mu(a0)<=C bar s^2` | D1; `Delta G_mu` | `a0` uses latent u only as comparator | orthogonality, U05,U09 | U11 | normalization fails/all T=0 | U05,U09 | NOT EXECUTED |
| U11 | objective comparison yields full `||hat a-tilde a||_n` bound with tolerance | conditional on D2 | optimizer and initial vector random | lambda/tolerance, M1 | U12-U14 | lambda zero or comparator distance term omitted | U09,U10,U24 | NOT EXECUTED |
| U12 | calibration holds for represented `f=g_mu-hat mu` with every remainder shown | D1 conditional on D2 | `hat mu,hat a` random | U02,U10,U11 | U13-U14 | fitted difference not legal | U02,U10,U11 | NOT EXECUTED |
| U13 | exact O error decomposition and each noise/comparator term bounded | additionally condition on X1:n,T1:n for epsilon | weights fixed conditionally | outcome centering, approximation | U14 | weights depend on Y1 | U08,U12 | NOT EXECUTED |
| U14 | complete O level-z tail integrates to `E error<=C(q+ay+x^2)` | all O events | estimator random | U09-U13,U21-U22 | missing `a h_n` or tolerance term | U09-U13,U21,U22 | NOT EXECUTED |
| U15 | comparator `m0(X1:n)` has objective `H_pi<=C bar t^2` | D1/D2; `Delta G_pi` | comparator vector fixed given X1:n | two-sample centering, U05-U08 | U16 | D2 outcome multiplier differs from assumed process | U05-U08 | NOT EXECUTED |
| U16 | objective comparison gives distance and two-sample calibration term by term | condition on D2 and X1:n only where legal | `hat m` depends on D2,X1:n | lambda, M1, U15 | U17,U19,U20 | treating T1/Y1 as absent when they enter | U15,U24 | NOT EXECUTED |
| U17 | uniform calibration permits `f=hat pi-g_pi` after D2 fitting | D1 conditional on D2 | fitted difference fixed conditionally | split independence, uniform supremum | U18-U20 | nonrepresented approximant | U01,U08,U16 | NOT EXECUTED |
| U18 | exact denominator expansion has a lower bound >=v-/2 and truncation status is explicit | D1 conditional on D2 | `e_pi` fixed as function; D1 random | U01,U05-U08 | U19-U20 | first-order `P1 u e_pi` survives | U01,U05-U08,U17 | NOT EXECUTED |
| U19 | exact R numerator identity lists epsilon, r_m, u e_pi, e_pi^2 terms | algebra; then nested conditioning | all fits/weights random at declared levels | PLM equations | U20 | sign or denominator mismatch | U16-U18 | NOT EXECUTED |
| U20 | complete R tail absorbs every term into `q+bx+y^2` and integrates | level-z event | estimator random | U15-U19,U21-U22 | extra `b bar t`, `d_all bar t`, or first-order term | U15-U19,U21,U22 | NOT EXECUTED |
| U21 | construct events for every `1<=z<=n` and integrate the actual tail | no illicit simultaneous-z claim required | event varies with z | boundedness/concentration | U14,U20 | fixed z0 substituted for family | U05-U08 | NOT EXECUTED |
| U22 | failure contribution is bounded after clipping with exact probability | unconditional | clipped estimator | beta bound, event probability | U14,U20,U23 | event only polynomial at wrong scale | U21 | NOT EXECUTED |
| U23 | selector, fallback, and envelope give global per-pair upper with uniform constant | public budgets only | branch deterministic | algebra/fallback assumptions | headline upper | unsafe cells not exhaustive | U14,U20,U22 | NOT EXECUTED |
| U24 | every fit/edit is Borel on the **selected Q1 per-pair** space | fixed pair; countable/rational actions | optimizer sample map random | frozen per-pair M1 | all estimators | Q2-style joint measurability silently used | formulation audit | BLOCKED AS GLOBAL CLAIM; PER-PAIR NOT EXECUTED |

The unique dependency roots would have been U03, U04, U05, U06, U07, U08,
and U24.  Because the selected Q1 formulation is a material correction, the
terminal gate was reached before any row could lawfully receive proof credit.

