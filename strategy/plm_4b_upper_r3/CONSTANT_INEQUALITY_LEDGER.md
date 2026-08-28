# Frozen Constant-Inequality Ledger

Freeze time: `2026-08-14T17:15:11.6196674+08:00`.

Status: `FROZEN BEFORE CLOSURE`.

All symbols are fixed by the DAG. A row passes only if its cited R3 proof
derives the displayed inequality without enlarging a constant.

| ID | Obligation | Frozen inequality |
|---|---|---|
| C01 | envelope/product bounds | every primitive or product multiplier used below is bounded by `B0^4` |
| C02 | norm equivalence | `|(P_n-P)f^2| <= K_H[r||f||_2+r^2+sqrt(z/n)||f||_2+z/n]` |
| C03 | multiplier process | `|(P_n-P)xi f| <= K_H[r||f||_2+r^2+sqrt(z/n)||f||_2+z/n]` |
| C04 | initial treatment fit | `||hat_pi-pi0||_2 <= K_fit(b+t+sqrt(z/n)+rho_n)` |
| C05 | joint initial fit | `|hat_beta-beta0|+||hat_mu-mu0||_2 <= K_fit(a+s+sqrt(z/n)+rho_n)` |
| C06 | HCS bridge | `bar r=C_rad(r vee h_n)` is admissible and `bar r^2 <= C_rad^2(r^2+2q)` |
| C07 | O comparator | `H_mu(a0)<=K_cmp bar_s^2` and `||a0-tilde_a||_n<=K_cmp(d_pi+sqrt(z/n))` |
| C08 | R comparator | `H_pi(m0)<=K_cmp bar_t^2` and `||m0-tilde_m||_n<=K_cmp(d_all+sqrt(z/n))` |
| C09 | objective comparison | weight/vector distance is at most `K_obj[d+sqrt(z/n)+sqrt(tau/lambda)]` |
| C10 | denominator safety | O oracle normalization exists and R denominator lies in `[v_/2,K_den]` on the registered event |
| C11 | O calibration | `|P_n f hat_a| <= P_n f^2 + K_cal[bar_s^2+lambda_O d_pi^2+z/n+tau_n]` for the required difference functions |
| C12 | R calibration | `|P_n(m0-hat_m)f| <= K_cal[||f||_2^2+bar_t^2+lambda_R d_all^2+z/n+tau_n]` |
| C13 | conditional noise | all centered weighted terms are bounded by `K_noise ||weight||_n sqrt(z/n)` plus `K_noise z/n` |
| C14 | tuning interval | `0<lambda_O,lambda_R<=1/16`, and `sqrt(tau_n/lambda)<=K_tol q` |
| C15 | approximate minimizers | `sqrt(tau_n)<=rho_n` and every objective-tolerance term is at most `K_tol q` |
| C16 | O rate absorption | every O remainder is at most `K_rate(q+T_mu)` |
| C17 | R rate absorption | every R remainder is at most `K_rate(q+T_pi)` |
| C18 | failure probability | each fixed bad event is at most `K_fail(en)^-8`; their finite union is at most `K_fail q` |
| C19 | clipping/expectation | clipped bad-event and integrated-tail contributions are at most `K_exp q` |
| C20 | uniformity | all constants depend only on `(B0,v_-,v_+,c_rad)` and not on `n,a,s,b,t,P,G_mu,G_pi` |

## Fatal rule

A needed inequality absent from this ledger, a backward dependency, an empty
tuning interval, or a proof requiring a problem-dependent constant triggers
the registered fatal gate. “Take a constant sufficiently large/small” is not
a pass.

