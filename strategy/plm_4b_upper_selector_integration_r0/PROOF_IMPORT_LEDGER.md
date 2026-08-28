# PLM-4B Upper Selector Integration R0 Proof-Import Ledger

Completed: `2026-08-27T17:49:26.9865456+08:00`.

## Import boundary

- Parent manuscripts: `paper/master_r8_r1/` and
  `paper/iclr2027_candidate_c6_r1/`.
- Derivatives: `paper/master_r9/` and
  `paper/iclr2027_candidate_c7/`.
- Sole changed scientific source in each derivative:
  `appendices/B_upper_proof.tex`.
- Final Appendix-B SHA-256 in both derivatives:
  `59413C838689659F7D90B95894B69F3408EB20A5513CDA7174035E56302ED6CB`.
- Parent-to-derivative Appendix-B diff: 229 inserted and 69 deleted lines.
  Every other non-build source is byte-identical to its parent, and the two
  derivative scientific source trees are byte-identical to each other.

## I1--I9 import

| Item | Imported result | Verification |
|---|---|---|
| I1 | `C_f,C_J,K_{1,*},C_rad,K_lambda,K_d,B_pi,B_all,vartheta_rho,delta_rho` are defined before data, budgets, fitted indices, and downstream constants. | One-definition and ordering gates pass. |
| I2 | Joint-class localization uses the explicit `C_J` radius and a separately line-broken but algebraically identical display. | DAG parser and zero-box-warning build pass. |
| I3 | Propensity and outcome comparators use distinct proof-only slacks `epsilon_cmp,pi` and `epsilon_cmp,mu`; each is removed by scalar tail-event continuity. | No `eta` remains; neither slack occurs in the selector or tuning. |
| I4 | Uniform countable square-process events and deterministic-comparator Bernstein bounds yield the empirical initial-fit events `(E_pi)` and `(E_mu)`. | Fitted indices are inserted only after the uniform event; no infinite event intersection is asserted. |
| I5 | O tuning is frozen, the safe cell implies `d_pi>=8 bar{s}` and `lambda_O<=1/64`, and cap-active/inactive/equality cases yield the empirical calibration radius. | B.12--B.20 replay closes. |
| I6 | The zero-treatment branch, `hat a`, O raw output, O clipped output, and its exact probability/risk absorption are explicit. | PI-C1/PI-C2 and raw/clipped gates pass. |
| I7 | R tuning, empirical/cap bridge, raw output, clipped output, and projection step are explicit. | B.21--B.30 replay closes. |
| I8 | The final O/R selector, tie rule, safe equality, zero fallback, and fixed-`Gamma` Q1 lift are explicit. | Fallback and quantifier-order gates pass. |
| I9 | Eight required hostile mutations plus the constant-DAG retuning mutation are rejected; historical exact/symbolic suites are replayed. | New gates `82/82` and `3/3`; registered historical suite `301/301`. |

## PI corrections

- PI-C1 is literal: the zero branch contains
  `\widehat a:=0,\qquad` followed by
  `\widehat\beta_O^{\rm raw}:=0.`
- PI-C2 uses `p_rho=v_-/B_0^2` and the exact chain
  `3 Pr(T_{1:n}=0) <= 3 exp(-p_rho n) <=
  3/sqrt(2 e p_rho) n^{-1/2}`.
- PI-C3 gives the two initial fits different comparator slacks and removes
  each by continuity of scalar tail events.
- PI-C4 freezes `K_lambda=1`, `K_d=8`,
  `vartheta_rho=B_pi/8`, and `delta_rho=vartheta_rho/C_rad`; capital
  `C_rad` is explicitly distinguished from model parameter `c_rad`.
- PI-C5 defines both raw and clipped O/R outputs and invokes projection
  nonexpansiveness before the clipped tail bounds.

No theorem statement, rate, quantifier, assumption, learner information,
lower bound, main-text claim, bibliography entry, figure, or citation was
changed.

