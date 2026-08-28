# Theorem Presentation Options

Status: `PRESENTATION DESIGN ONLY; MATHEMATICS UNCHANGED`.

## Option 1 — Full formula immediately

Display

`m_M1 asymp n^-1/2+(a+s^2)(b+t^2)+(s wedge t)^2+t(a wedge t)+s(b wedge s)`

at first contact.

- **Nonexpert readability:** low.
- **Cognitive load:** highest; five mechanisms arrive without a map.
- **Prior-work comparison:** difficult; reviewer may see only a longer version
  of the Gu/TAME expressions.
- **Misread risk:** highest risk of “just algebra.”
- **Disposition:** reject as the controlling presentation.

## Option 2 — Define A/B/M/O/P, then compact formula

Define `A=a+s^2`, `B=b+t^2`, `M=(s wedge t)^2`,
`O=t(a wedge t)`, `P=s(b wedge s)`, then display `m_M1 asymp q+AB+M+O+P`.

- **Nonexpert readability:** moderate after budget definitions.
- **Cognitive load:** compact, but the reason for O/P is still hidden.
- **Prior-work comparison:** clean for specialists: Gu owns `q+AB+M`; O/P are
  the residual.
- **Misread risk:** moderate; the notation can still look engineered after the
  fact.
- **Disposition:** use inside Main Theorem 1, not as first exposure.

## Option 3 — Truncation laws first, then compact characterization

First show the two switches:

| Orientation | Product regime | Saturation regime |
|---|---|---|
| O | `a<=t: O=at` | `a>t: O=t^2` |
| P | `b<=s: P=bs` | `b>s: P=s^2` |

Then define `q,A,B,M,O,P` and state `m_M1 asymp q+AB+M+O+P`.

- **Nonexpert readability:** highest; the reader learns the finding before the
  notation.
- **Cognitive load:** two threshold laws, then one compact assembly.
- **Prior-work comparison:** strongest; `q+AB+M` is visibly inherited and O/P
  are visibly the missing mechanisms.
- **Misread risk:** lowest; two lower theorems, rather than algebra, motivate
  the added terms.
- **Disposition:** **unique recommendation**.

## Frozen choice

`OPTION 3 — TRUNCATION LAWS FIRST`.

## Statement hierarchy and numbering

1. **Definition 1 — Four-budget M1 PLM experiment.** Main Section 2.
2. **Main Theorem 1 — Four-budget minimax characterization under M1.** Main
   Section 3; expected L1 loss, quantifiers, universal-constant dependence.
3. **Corollary 1 — Open-regime capacity phase map and positive thickening.**
   Main Section 3; one compact statement, not multiple cosmetic corollaries.
4. **Theorem 2 — O directional lower bound.** Main statement and roadmap in
   Section 4.1; full proof Appendix D.
5. **Theorem 3 — P directional lower bound.** Main statement and roadmap in
   Section 4.2; full proof Appendix E.
6. **Theorem 4 — Matching measurable upper under M1.** Result-level statement
   in Section 5; full proof Appendix C.
7. **Lemma 5 — Structural envelope equivalence.** `W asymp X` in Section 5;
   full `V/W` constants in Appendix G.

The numbering makes the main characterization logically primary while giving
the O/P evidence dedicated theorem status. Upper and algebra cannot appear
before Theorems 2–3 in the main narrative.

## Paper-facing theorem content fields

Main Theorem 1 must contain, without prose embellishment:

- public M1 class-pair experiment;
- every legal `(a,s,b,t) in [0,1]^4` and `n>=1`;
- expected absolute coefficient risk;
- `inf` estimator before distribution supremum and outer class scope;
- two universal constants depending only on fixed regularity constants;
- compact `q+AB+M+O+P` display;
- cross-reference to Definition 1 and Appendix B.

It must not contain priority, adaptive, runtime, normality, or general
semiparametric wording.
