> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B `c_rad` K0 — Adversarial Reviewer-2 Report

Classification: internal AI-assisted red team; zero human-audit credit.

## Strongest attacks

1. **“The rescaling only hides a threshold.”** Rejected for the local issue: `lambda=min{1,192c/23}` is strictly positive for every fixed `c>0`, so no positive threshold exists.
2. **“P scales the wrong nuisance and breaks moment matching.”** Rejected: `gamma`, `Delta`, and `kappa` all scale by the same `lambda`, while `eta` is fixed; `Delta(v+eta^2)=eta(kappa+gamma)` is preserved exactly.
3. **“O's denominator kills the target rate.”** Rejected: recomputing `Delta=gamma eta/(v+gamma^2)` yields a lower coefficient `lambda m/[1024(v+m^2/16)]`, fixed in `rho`.
4. **“M needs two independent small constants.”** Rejected: one fixed `lambda` certifies both public classes; the gap pays `lambda^2`, still a fixed positive constant.
5. **“The exponential dictionary was tuned to the old amplitude.”** Rejected: its size is unchanged while Gram energies do not increase; entropy and TV bounds become conservative.
6. **“Only the critical radius was checked.”** Rejected: a global finite-class bound is divided by `3r`, so it certifies every larger radius.
7. **“Zero is just a harmless convention.”** Rejected: class collapse at `c=0` and the cell `a=b=0,s=t=1` contradict the positive constant lower bound.
8. **“Terminal A proves the paper.”** Rejected. S-001/M-001, S-002, M-002, M-003, M-004, and novelty/significance remain open; the candidate stays mathematically contested at 82%.

## Reject-level residual objection

Even after Ω-T01/T02 are locally resolved, the manuscript cannot be represented as proof-complete. The all-`n` P/O/M splice invokes the scalar lower certificate already hit by S-002, and other upper/boundary defects remain registered. In addition, the scientific increment is concentrated in O/P under an information-rich public-pair model and remains borderline for ICLR.

## Local K0 verdict

The arbitrary-positive-`c_rad` construction is technically credible and survives the strongest amplitude/entropy/TV attacks. The correct local terminal is A, but any claim beyond “`c_rad` membership repair exists for every fixed positive value” would overstate the evidence.

