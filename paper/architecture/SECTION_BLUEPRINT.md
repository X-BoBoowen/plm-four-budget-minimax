# Section Blueprint

Status: `PARAGRAPH JOBS ONLY — NO ABSTRACT OR INTRODUCTION PROSE`.

## Reader workflow

The architecture answers questions in this order:

1. Why downstream estimation with black-box nuisance learners is an ML
   problem.
2. What classical product-rate reasoning omits.
3. What opposing-capacity truncation means before showing the full formula.
4. Which theorem and hard families make the phenomenon unavoidable.
5. Which pieces are inherited from Gu, TAME, and structure-agnostic lower
   bounds.
6. How the result changes interpretation of learner capacity.
7. Where M1, known-budget, PLM, and collision boundaries stop the claim.

## 1. Introduction — five paragraph jobs

| Paragraph | Single job | Required content | Required citation/attribution | Forbidden content |
|---:|---|---|---|---|
| I1 | Relevance | downstream target error depends on two black-box nuisance learners whose approximation and stochastic errors need not be interchangeable | Gu et al.; broad DML/black-box context from verified primary sources | long formula; estimator details; practical-superiority claim |
| I2 | Existing intuition | explain the two-total-radius/product-rate account and why it is a natural baseline | Gu et al.; anchored structure-agnostic sources | claiming the baseline is wrong everywhere |
| I3 | Exact gap | identify the native four-budget nonmatching bracket and distinguish upper architecture from missing lower mechanisms | Gu Appendix A.1; TAME Thm. 3.1/Cor. 3.2 | implying the four-budget setup or O/R editing is ours |
| I4 | Finding | introduce the two threshold laws `a` versus `t` and `b` versus `s`; only then preview the complete law and O/P hard evidence | local Main Theorem 1, Theorems 2–3 | opening with `q+AB+M+O+P`; `first`/`novel` |
| I5 | Bounded contribution and attribution | list matching law, capacity phenomenon, native O/P evidence, upper closure; cede prior components and name M1/known-budget limits | Gu; TAME; Jin–Syrgkanis; Jin–Mackey–Syrgkanis; Balakrishnan–Kennedy–Wasserman | abstract-like prose; adaptation; arbitrary-class claim |

First-page acceptance sentence must be inferable by the end of I4: the paper
turns an explicit nonmatching four-budget bracket into a matching phase law by
identifying two capacity-truncated lower mechanisms.

## 2. Problem setup

Subsection sequence:

1. **Observation model and target:** bounded PLM law, scalar coefficient,
   treatment residual-variance/overlap constants, `2n` sample convention.
2. **Public black-box interface:** public outcome and propensity class
   representations and exactly what the estimator observes.
3. **Four budgets:** `a,s,b,t`, separating population approximation from
   all-radii/localized stochastic complexity; state that they are declared
   upper indices, not realized errors.
4. **M1 in main text:** countable pointwise-dense measurable representation,
   Borel approximate selection, and standard-class applicability.
5. **Risk and minimax quantifiers:** expected absolute error; estimator fixed
   before distribution supremum; outer public-class scope.
6. **Known-budget boundary:** selector/radii may use declared budgets; no
   unknown-budget adaptation or arbitrary encoding.

Non-deletable display: minimax order and public-information interface. M1 and
known budgets may not be moved solely to the appendix.

## 3. Main characterization

Order within the section:

1. Two-line phenomenon box, before the main theorem:
   `a<=t: O=at`, `a>t: O=t^2`; `b<=s: P=bs`, `b>s: P=s^2`.
2. Define `q,A,B,M,O,P,X`.
3. State Main Theorem 1: `m_M1 asymp q+X` with quantifiers and constant
   dependence.
4. Plain-language interpretation: four mechanisms plus parametric floor;
   algebra is not the information-theoretic evidence.
5. Compact 2-by-2 O/P regime table, including the separate `M` boundary.
6. Polynomial separation ray `a=t=n^-1/8`, `b=s=0`, and its P analogue.
7. Positive-thickness Corollary 1: the regimes persist under positive unused
   budgets.
8. Explicit non-implications: no exact constants, normality, adaptation,
   runtime, arbitrary-class or general-functional theorem.

This section answers reader questions 3, 4, 6, and 7 without proof detail.

## 4. Why capacity truncation occurs

This is the longest technical main-text section.

### 4.1 O orientation

- Question: why an outcome approximation amplitude cannot create more than
  `t(a wedge t)` separation against propensity stochastic capacity.
- Objects shown: one public singleton outcome learner, propensity Walsh
  dictionary with log-cardinality proportional to `n t^2`, common observed
  channel, target separation of order `t(a wedge t)`.
- Evidence: Theorem 2 statement and a four-step proof roadmap; complete
  calculations in Appendix D.
- Interpretation: the minimum is imposed by indistinguishability, not output
  clipping.

### 4.2 P orientation

- Question: why propensity approximation against outcome stochastic capacity
  requires an independent hard family.
- Objects shown: outcome Walsh dictionary, propensity singleton,
  `s(b wedge s)` separation, residual-variance safety contraction, and distinct
  Gram kernels.
- Evidence: Theorem 3 statement and a four-step proof roadmap; complete proof
  in Appendix E.
- Non-deletable sentence job: P is conceptually dual but not a formal symmetry
  corollary.

### 4.3 Information barrier and synthesis

- Compare product and saturation regimes.
- Explain how dictionary exponent funds only an opposing-capacity-scale hidden
  amplitude.
- Link O/P to Main Theorem 1 and positive thickening.
- State that generic fuzzy hypotheses are inherited; the contribution is the
  native class-capacity construction and resulting matching law.

## 5. Matching upper bound

Closure-only structure:

1. First sentence job: TAME provides the closest O/R editing architecture;
   the present upper is used only to close the native M1 characterization.
2. State Theorem 4 at result level: public budget-aware O/R routing,
   measurable approximate fits, safe fallback, clipping, and risk `q+X`.
3. State Lemma 5: `W=min{T_mu,T_pi} asymp X`; explain that it is algebraic.
4. One short proof roadmap: branch oracle bounds -> public routing -> fallback
   -> `W asymp X`; send all calibration, constants, tail integration and
   measurability details to Appendix C.

No claim of a new estimator architecture or independent algorithmic advance.

## 6. Related work

Five mechanism-grouped paragraphs/subsections:

1. DML/orthogonal product-rate reasoning.
2. Structure-agnostic and anchored minimax lower bounds.
3. Black-box editing and TAME O/R upper architecture.
4. Approximation versus stochastic learner complexity and undersmoothing.
5. Closest native four-budget bracket.

Each ends with an exact scope boundary; Table 1 gives the field-level
comparison. No paper-by-paper chronology and no dismissive wording.

## 7. Discussion and limitations

Three paragraph jobs:

1. **Meaning:** the rate law distinguishes error magnitude from statistical
   exposability and changes diagnosis of learner capacity.
2. **Limits:** public budgets, no adaptation, M1, PLM-specific target,
   no normality/runtime/practical-superiority claim.
3. **Forward boundary:** unknown-budget adaptation and broader functionals are
   separate future theorem programs; recheck TAME/current sources before
   submission because the 2026 collision neighborhood is active.

## Appendix order

A. Notation, formal M1 details, minimax quantifiers.  
B. Main theorem assembly and source/anchored import boundary.  
C. Complete measurable upper proof and constant DAG.  
D. Complete O lower proof.  
E. Complete P lower proof.  
F. Source/anchored lower attribution and max-to-sum combination.  
G. `V asymp X` and `W asymp X` algebra.  
H. Positive thickening and polynomial rays.  
I. Proof, boundary, and counterexample audits.

The appendix is complete, but no main claim may rely on a reviewer discovering
its significance there.
