# PI Corrections to K1 Integration Specification

## Freeze

- Frozen at: `2026-08-27T17:09:21.1409476+08:00`
- Status: `CONTROLLING OVER K1 INTEGRATION-SPEC WORDING`

## PI-C1: zero-vector LaTeX

Use exactly

```latex
\widehat a:=0,\qquad
\widehat\beta_O^{\rm raw}:=0.
```

The malformed token `0,qquad` is prohibited.

## PI-C2: zero-treatment expectation constant

With `\(p_\rho=v_-/B_0^2\)`, use

```latex
\[
3\Pr(T_{1:n}=0)
\le 3e^{-p_\rho n}
\le \frac{3}{\sqrt{2ep_\rho}}\,n^{-1/2}.
\]
```

The ambiguous K1 draft expression containing `3(2e,...)^{-1/2}` is
prohibited.

## PI-C3: separate comparator slacks

- Propensity fit: `\varepsilon_{\rm cmp,\pi}>0`.
- Joint outcome fit: `\varepsilon_{\rm cmp,\mu}>0`.
- Each scalar tail inequality has a slack-independent failure bound and passes
  to zero by continuity of tail events.
- No infinite comparator-event intersection, common finite union, estimator
  tuning, or selector threshold may contain either slack.

## PI-C4: immutable estimator tuning

Freeze before budgets, public pair, law, or data:

```latex
K_\lambda=1,\qquad K_d=8,\qquad
\vartheta_\rho=\frac{B_\pi}{8},\qquad
\delta_\rho=\frac{\vartheta_\rho}{C_{\rm rad}}.
```

Lowercase `c_{\rm rad}` is the model-field parameter.  Capital
`C_{\rm rad}` is the proof/estimator inflation constant.  Downstream
`K_5,\ldots,K_{13},C_O,C_R,C_\rho` may depend on frozen tuning but may not
alter it.

## PI-C5: total Borel estimator

Appendix B must define the zero and nonzero treatment-vector branches,
`\widehat a`, both raw branch outputs, both clipped branch outputs, the final
selector, and the zero fallback.  B.18/B.20 and B.29/B.30 may use clipped
symbols only after explicitly invoking projection nonexpansiveness.

