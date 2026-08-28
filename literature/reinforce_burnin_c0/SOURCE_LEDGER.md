# RBF-C0 Primary Source Ledger

## Evidence classes

- `FULL TEXT`: primary paper opened; relevant theorem, algorithm, and appendix
  inspected.
- `LOCATOR ONLY`: search/citation page; cannot support theorem collision or
  noncollision.
- Successful-paper count is by independent paper, not version.

## Successfully read primary papers (`9/10` maximum)

### RBF-S01 — Robertson et al. (2025)

- Title: *REINFORCE Converges to Optimal Policies with Any Learning Rate*.
- Venue: NeurIPS 2025.
- URL: <https://papers.neurips.cc/paper_files/paper/2025/file/17a84369cf6e2803101294b5d74dd92c-Paper-Conference.pdf>.
- Status: `FULL TEXT`, 44 pages, official proceedings.
- Material locators: Algorithms 1--2; Lemma 4.1; Theorem 4.2; Lemma 5.1;
  Theorem 5.2; Theorems E.1--E.3; equations (252)--(270).
- Use: controlling source endpoint.

### RBF-S02 — Klein, Weissmann, and Döring (2024)

- Title: *Beyond Stationarity: Convergence Analysis of Stochastic Softmax
  Policy Gradient Methods*.
- Venue: ICLR 2024.
- URL: <https://arxiv.org/pdf/2310.02671>.
- Status: `FULL TEXT`, 54 pages; OpenReview route failed, arXiv succeeded.
- Material locators: Theorems 3.5 and 4.1; Lemma D.9; simultaneous and dynamic
  sampled-gradient algorithms.
- Use: closest finite-horizon high-probability comparison.

### RBF-S03 — Labbi, Tiapkin, Mangold, and Moulines (2026)

- Title: *Beyond Softmax and Entropy: Convergence Rates of Policy Gradients
  with f-SoftArgmax Parameterization & Coupled Regularization*.
- Venue: ICLR 2026.
- URL: <https://arxiv.org/pdf/2601.12604>.
- Status: `FULL TEXT`, 63 pages.
- Material locators: Algorithm 1; Theorem 4.3; Corollaries 4.4--4.6.
- Use: current parameterization/regularization lineage; adjacent only.

### RBF-S04 — Mei, Xiao, Szepesvari, and Schuurmans (2020)

- Title: *On the Global Convergence Rates of Softmax Policy Gradient
  Methods*.
- Venue: ICML 2020.
- URL: <https://proceedings.mlr.press/v119/mei20b/mei20b.pdf>.
- Status: `FULL TEXT`, 10 pages, official PMLR.
- Material locators: Algorithm 1; Theorem 4; Theorems 9--10.
- Use: exact-gradient rate and initialization-dependence ancestor.

### RBF-S05 — Li et al. (2021)

- Title: *Softmax Policy Gradient Methods Can Take Exponential Time to
  Converge*.
- Venue: COLT 2021.
- URLs: <https://proceedings.mlr.press/v134/li21b/li21b.pdf> and
  <https://arxiv.org/pdf/2102.11270>.
- Status: `FULL TEXT`; official four-page extended abstract plus 69-page arXiv
  version, counted once.
- Material locator: Theorem 1 and hard-MDP construction.
- Metadata audit: PMLR lists Gen Li, Yuting Wei, Yuejie Chi, Yuantao Gu, and
  Yuxin Chen; arXiv v3 omits Yuantao Gu. This is recorded as a version-level
  author-list discrepancy. No global bibliography was changed.
- Use: exact-gradient `Omega(1/eta)` and horizon/state lower lineage.

### RBF-S06 — Lu, Aghaei, Raj, and Vaswani (2024)

- Title: *Towards Principled, Practical Policy Gradient for Bandits and
  Tabular MDPs*.
- Venue: RLJ/RLC 2024.
- URL: <https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_35.pdf>.
- Status: `FULL TEXT`, 67 pages, official proceedings.
- Material locators: exact Armijo method; stochastic Update 2; Theorems 5--6
  and corollaries.
- Use: practical adaptive/decaying-step comparison; not the same learner.

### RBF-S07 — Mei et al. (NeurIPS 2024)

- Title: *Small Steps No More: Global Convergence of Stochastic Gradient
  Bandits for Arbitrary Learning Rates*.
- Venue: NeurIPS 2024.
- URL: <https://papers.nips.cc/paper_files/paper/2024/file/8815c983a1f46b477fe4fbf7042a3ba3-Paper-Conference.pdf>.
- Status: `FULL TEXT`, 41 pages; OpenReview route failed, official PDF
  succeeded.
- Material locators: Algorithm 1; Lemma 2; Theorems 2--3; Appendix C.
- Use: closest arbitrary-rate bandit ancestor; rate begins after implicit
  `tau`.

### RBF-S08 — Mei et al. (“Stochastic Gradient Succeeds”)

- Title: *Stochastic Gradient Succeeds for Bandits*.
- Venue/version: ICML 2023 primary paper as carried in the arXiv manuscript.
- URL: <https://arxiv.org/pdf/2402.17235>.
- Status: `FULL TEXT`, 39 pages.
- Material locators: Algorithm 1; Theorems 5.1, 5.5, and 5.6.
- Use: small problem-specific constant-step quantitative ancestor.

### RBF-S09 — Zhang et al.

- Title: *Sample Efficient Reinforcement Learning with REINFORCE*.
- URL: <https://arxiv.org/pdf/2010.11364>.
- Status: `FULL TEXT`, 22 pages.
- Material locators: Algorithms 1--2; Proposition 3; Theorems 5--6;
  Corollary 7.
- Use: high-probability stopping/regret ancestor with log barrier, phases,
  decaying steps, and truncation.

## Locator-only records

### RBF-L01 — Robertson official abstract

- URL: <https://papers.neurips.cc/paper_files/paper/2025/hash/17a84369cf6e2803101294b5d74dd92c-Abstract-Conference.html>.
- Role: metadata locator only; theorem evidence came from RBF-S01.

### RBF-L02 — Visible citation-index record

- URL: <https://www.connectedpapers.com/main/321d8a1def68c8fd2d615a32ee9c8569c3e5d6d2>.
- Observation: displayed `0 Citations`; graph states it is similarity-based.
- Role: forward-citation locator only; no novelty or exhaustive-absence credit.

## Ledger conclusion

Nine independent primary papers were read successfully; two route failures
were access challenges. The frozen ten-paper maximum was not exhausted by
force. No direct/equivalent Residual-A theorem was identified, while multiple
adjacent result families were reconstructed. Search non-hit receives zero
novelty credit.
