> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# K3-R1 Technical-Validity Review

## Recommendation

`ACCEPT THE AUTHORITATIVE MAX-RADIUS RE-CERTIFICATION; REJECT ORIGINAL K3 TERMINAL A.`

## Independent definition comparison

The authority uses `C_rad(s vee h)` and `C_rad(t vee h)`; K3 used `s+C_rad h` and `t+C_rad h`. These are neither identical nor predicate-equivalent. The submitted family with `s=b=2eta/C_rad`, `a=t=0`, and sufficiently small actual `h_n` makes additive O-safe but max O-unsafe. The original K3 therefore invoked an O theorem outside the theorem's certified public cell.

## Independent fallback recalculation

Let `delta=eta/C_rad`.

- If `h>delta`, `h^2<=2q` gives `q>delta^2/2`.
- If max O-unsafe and `h<=delta`, then `max(s,h)>delta`, so exactly `s>delta`. Orientation gives either `M>=s^2/4` or `P>s^2/2`.
- If max R-unsafe and `h<=delta`, exactly `t>delta`; the mirror gives either `M>=t^2/4` or `O>t^2/2`.

Thus `3<=12delta^{-2}(q+X)`. This proof directly corresponds to the max predicate and needs no additive-radius `delta/2` repair.

## Other fatal checks

- The O and R safe predicates, equality conventions, constants, and branch identities match their certificates literally.
- The max partition is disjoint and exhaustive.
- `T_selected<=2W` and `W<=24X` contain no radius premise.
- The Borel map and `sup_Gamma inf_delta_Gamma sup_P` lift are correctly ordered.
- No assumption, retuning, selector modification, or counterexample survives.

Technical verdict: Terminal A of K3-R1 is correct at the frozen M1 upper scope.

