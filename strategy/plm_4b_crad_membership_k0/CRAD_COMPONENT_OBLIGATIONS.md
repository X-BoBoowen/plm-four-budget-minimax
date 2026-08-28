# c_rad Component Obligations

Status: `FROZEN BEFORE NEW K0 DERIVATION`

Freeze time: `2026-08-24T14:31:53.1836395+08:00`

P, O, and M must each receive an independent table with the following twenty rows:

1. Walsh amplitude.
2. Nuisance-truth amplitude.
3. Public-class amplitude.
4. Dictionary size `p`.
5. `log p` including the ceiling.
6. Localized Rademacher complexity.
7. Normalized all-radius ratio.
8. Approximation budget.
9. Target separation.
10. Exact residual variance.
11. Boundedness/positivity.
12. Common reference.
13. Gram energy.
14. chi-square/TV.
15. Le Cam expected-loss conversion.
16. Small-budget branch.
17. Small-`n` branch.
18. All-`n` splice.
19. Zero-budget boundary.
20. Final component-constant dependence on `rho`.

For each row the record must state: original value, proposed `c_rad`-dependent value, required inequality, and exact proof. “By symmetry,” “similarly,” and a search non-hit do not discharge a row.

The certificate must distinguish: class amplitude, truth amplitude, approximation radius, dictionary entropy, target gap, likelihood energy, and testing distance. It must show which quantities change and which remain byte-for-byte/formula-for-formula the same.

