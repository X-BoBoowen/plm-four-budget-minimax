# Frozen upper-bound architecture

Status: FROZEN BEFORE K2 DERIVATION

Freeze time: 2026-08-24T15:48:42.3274047+08:00

## Immutable architecture

- Three-way data split and all public model/envelope assumptions are unchanged.
- The Candidate's target rates, P/O/M estimators, clipping rule, fallback rule, and maximum-to-sum assembly are unchanged.
- The frozen scales remain h_n=sqrt(log(en)/n), bar-s proportional to s vee h_n, bar-t proportional to t vee h_n, rho_n=n^-6, and tau_n=n^-12.
- O is the safe branch x<=y; R is the safe branch y<x.
- The O branch uses d_pi=min(2B0, K_d(y+bar-s+rho_n)) and lambda_O=K_lambda(bar-s/d_pi)^2.
- The R branch uses d_all=min(6B0, K_d(x+y+bar-t+rho_n)) and lambda_R=K_lambda(bar-t/d_all)^2.
- The proof must hold pointwise for each fixed z in the declared concentration range before tail integration.

## Permitted correction form

K2 may replace invalid proof steps, expose previously hidden intermediate terms, and correct source-to-term mappings. It may not alter the estimator or headline rate. If the existing architecture cannot support a correct proof without stronger assumptions or a new estimator, Terminal A is forbidden.

## Protected scientific artifacts

Candidate-C1-R1, Master-R3, canonical bibliography, K0, K1, K3-R1, K5--K11, and all source review reports are read-only evidence inputs.
