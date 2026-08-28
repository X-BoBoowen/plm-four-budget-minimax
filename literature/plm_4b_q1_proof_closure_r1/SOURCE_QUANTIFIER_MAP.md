# Source-to-Q1 Quantifier Map

Primary source: Gu, Yin, Cai and Fan, arXiv:2606.06368v1, equations (A.1),
(A.2) and Theorem A.1.

| Field | Source | Frozen Q1 | Verdict |
|---|---|---|---|
| sample | `2n` iid observations | two blocks of `n` | exact up to notation |
| outer object | supremum over outcome/propensity classes | supremum over represented public pairs | same order after an M1 embedding |
| estimator | tailored to the fixed classes/black-box models | Borel and tailored to fixed `Gamma` | same information order |
| law supremum | after estimator | after estimator | match |
| loss/target | expected absolute beta error | same | match |
| approximation | uniform class-to-black-box certificate | per-law distance certificate | source hard class would imply ours |
| stochastic budget | all-radii localized difference complexity | same declared form | field match, constants must be tracked |
| boundedness | lower experiment bounded by 3 | bounded by fixed `B0>=3` | match for unscaled source families |
| variance | constant `v>=1/3` | `v in [v_-,v_+]` | not an arbitrary-interval match |
| M1 | not named | countable pointwise-dense Borel representation | requires construction-level bridge |

Equation (A.2) is `sup_pair inf_estimator sup_law`, not the Candidate-C0
untagged `inf_estimator sup_union`.  The quantifier transfer is therefore
positive.  The theorem-level lower statement alone does not identify all hard
pairs needed to certify M1 and variance placement.

