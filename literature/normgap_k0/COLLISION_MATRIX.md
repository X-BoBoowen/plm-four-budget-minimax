# NORMGAP-K0 collision matrix

| work | native input/access | rank/norm | conclusion | relation to frozen target |
|---|---|---|---|---|
| Moitra--Risteski--Rohatgi 2026 | exact smoothed-score oracle; bounded support | rank-one NSD; unrestricted/exponential norm in hard family | `W_2` hardness for runtime independent of `A` | direct source; leaves exactly this gap |
| Koehler--Lee--Risteski 2022, Thm H.1 | explicit cube Ising model | negative rank one; unrestricted integer spike | TV sampling hardness via number partitioning | direct ancestor; same magnitude weakness |
| Koehler--Lee--Risteski 2022, Thm 1.1 | explicit Ising interaction | fixed negative spectral mass | sampler exponential in negative eigenvalue | no `poly(||A||)` arbitrary-base algorithm |
| Bruna--Han 2024 | denoising oracle plus linear measurement | generic quadratic tilt, potentially high rank | Ising hardness / tilted-transport positives | no polynomial-norm rank-one boundary |
| Gupta et al. 2024 | learned/well-modeled prior and `m` measurements | normalized measurement operator, generally rank `m` | OWF posterior hardness | different access, quantifiers, rank, and assumption |
| Xun--Gupta--Price 2025 | approximate scores plus log-concave prior | linear posterior | polynomial annealed Langevin | structural prior assumption excludes arbitrary base |
| Xun--Price 2026 | adaptive **approximate** smoothed-score oracle | unconditional targets, no reward matrix | `tilde Omega(sqrt d)` score-query lower bound | forbidden approximate-score model; not exact-score G3 |
| Mikulincer--Sohn 2025 | explicit cube Ising model | negative rank-one outlier in bounded regime plus PSD background | rapid Glauber mixing | positive structured special case; consistent with G1 obstruction |
| Dandapanthula--Boffi 2026 | practical/analytic guidance fields | Gaussian and mixture quadratic rewards | finite-particle bias | not a worst-case complexity result |
| partition/knapsack algorithms | explicit integer coefficients | scalar projection width `U` | pseudo-polynomial computation | standardness ancestor for G1, not arbitrary-base collision |

## Field-level verdict

- **Direct positive-hardness collision:** none located.
- **Direct universal-algorithm collision:** none located.
- **Direct obstruction ancestor:** yes.  Koehler et al. already use the same
  large-spike number-partitioning mechanism; Mikulincer--Sohn give a modern
  fast-mixing positive regime for structured negative-outlier Ising models.
- **Current post-source closure of the norm caveat:** none located by the
  cutoff.  This is a search result, not novelty evidence.
- **Standardness:** the projection-state DP is mathematically natural and
  below the positive-paper bar, even though the exact Gibbs sampling/error
  bookkeeping here is written out completely.

