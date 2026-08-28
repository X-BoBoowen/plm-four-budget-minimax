# JDP-ADV-LB-K0 Narrow Source Ledger

Status: `PRIMARY FULL-TEXT AUDIT COMPLETE`

Search date: `2026-08-13`  
New primary full texts inspected: `4/8` maximum.  
Search non-hits receive zero novelty or scientific credit.

## 1. Decisive source

### S1 — Asi, Feldman, Koren, Talwar (COLT 2023)

- Title: *Private Online Prediction from Experts: Separations and Faster Rates*.
- Primary full text:
  https://proceedings.mlr.press/v195/asi23a/asi23a.pdf
- Exact interfaces used:
  - Definition 1, pp. 5--6: DP of the full online output under one replaced
    data point, with privacy robust to adaptive adversaries;
  - Algorithm 1, p. 6: Private Shrinking Dartboard;
  - Theorem 2, pp. 6--7: simultaneous regret and `(epsilon,delta)` privacy;
  - Corollary 3, p. 7 and proof pp. 16--17: for oblivious `[0,1]^N` losses,
    `O(sqrt(n ln N)+n^(1/3)ln^(1/3)(1/delta)ln N/epsilon)` regret.
- Match to K0: the sparse exploration wrapper produces exactly one bounded
  expert-loss vector per used raw record; conditional utility losses are
  oblivious, while privacy remains worst-case. Each half is a separate
  instance on disjoint records.
- Residual mismatch: the paper is not a contextual-bandit theorem and does
  not state K0's reduction. The reduction and future-only post-processing
  proof are supplied in `PHASE_PRIVATE_FALSIFIER.md`.
- Scientific effect: decisive falsifier of the exact-family universal lower
  lemma. This is not a novelty claim.

## 2. Current corroborating source

### S2 — Asi, Koren, Liu, Talwar (NeurIPS 2024)

- Title: *Private Online Learning via Lazy Algorithms*.
- Primary full text:
  https://papers.nips.cc/paper_files/paper/2024/file/cb775ebc750e0454a470fc99c5accc85-Paper-Conference.pdf
- Exact interface: Theorem 3.10, pp. 7--8, gives approximate-private OPE
  regret
  `O(sqrt(n log N)+n^(1/3)log N/epsilon^(2/3))`
  up to the theorem's displayed privacy setup.
- Relation: strengthens the conclusion that low-switching private OPE is far
  below a `sqrt(T/epsilon)` penalty along the exponential-horizon K0
  sequence. It is not needed for the certificate because S1 has the cleaner
  exact `delta` display and stronger privacy interface for the reduction.
- Collision status: adjacent/stronger upper technology, not an exact theorem
  about the K0 bandit family.

## 3. Backward ancestor

### S3 — Agarwal and Singh (ICML 2017)

- Title: *The Price of Differential Privacy for Online Learning*.
- Primary full text:
  https://proceedings.mlr.press/v70/agarwal17a/agarwal17a.pdf
- Exact interface: full-information private online learning with separated
  `sqrt(T)` and privacy terms; its prediction-with-experts specialization has
  a linear-in-number-of-experts privacy term.
- Relation: establishes the earlier private-online-learning route but is not
  itself enough for K0 because `N=2^b`; S1 removes the fatal expert-count
  dependence in the relevant horizon exponent.
- Collision status: ancestor, not decisive.

## 4. Adversary/privacy boundary source

### S4 — Li, Wang, Ye (NeurIPS 2024)

- Title: *The Limits of Differential Privacy in Online Learning*.
- Primary full text:
  https://papers.neurips.cc/paper_files/paper/2024/file/77fa8253adfc8b33209639f3e9985741-Paper-Conference.pdf
- Exact interfaces used: Definition 2.3 and the adaptive-DP discussion,
  pp. 3--4; Theorems 3.3--3.4, pp. 4--5; Appendix F's private OPE
  constructions.
- Relation: warns that pure/approximate and oblivious/strong-adaptive
  distinctions are theorem-relevant. K0 avoids drift by using an allowed
  positive `delta` and a record-to-loss map independent of the private expert.
- Collision status: boundary source only; its realizable/mistake results do
  not prove or refute the K0 rate.

## 5. Carry-forward contextual-bandit endpoints

The A0 source ledger remains authoritative for Azize--Basu, Shariff--Sheffet,
He--Zhang--Zhang, Chen et al., and Sarmasarkar. They were not recounted as new
full texts. No carry-forward theorem supplies the exact-family lower. The new
fact is that private OPE plus the exact sparse-exploration reduction supplies
a same-family upper.

## 6. Search disposition

The theorem-level queries were restricted to private online prediction from
experts, low-switching/lazy private algorithms, full-information private
online learning, and adaptive-versus-oblivious privacy. No general bandit
lower search or new hard family was opened. The exact-family lower is killed
by S1; novelty search is therefore terminated.

