> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# K0 Technical-Validity Review

I attacked the proof at its probability interfaces rather than accepting the
R3 summary.

- D2-selected functions are never inserted into pointwise D1 inequalities;
  the supremum is constructed first.
- `hat m` depends on D2 and D1 covariates only, so conditioning on `FX` does
  not freeze the centered treatment residual.
- Outcome-noise bounds condition one layer later on D1 treatments but not
  outcomes.
- D2 `Yf` is decomposed into centered `xi f` and fixed-multiplier `m0f`;
  neither requires a product class.
- The quadratic and subcritical-radius steps use contraction and set
  inclusion, not star-shaped rescaling.
- The proof retains `delta_z/sqrt(lambda)` and checks its integrated cost;
  it does not hide it in `d_all`.
- The finite allocation and tower-property deconditioning give an actual
  common event with `K exp(-z)` failure.

Technical verdict: `TARGET LEMMA VALID UNDER FROZEN M1`.  This report does
not validate the remaining upper proof.

