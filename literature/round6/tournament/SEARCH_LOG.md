# Phase 3R6 Tournament Search Log — R6-P01

**Search window:** 2026-08-09, after D-0048 protocol freeze.  
**Cutoff used:** 2026-08-09.  
**Evidence rule:** primary full text or official proceedings/arXiv record for theorem comparison; secondary indexes were used only to discover a primary record. Search non-hit is never novelty evidence.

## Mandatory direct-source inspection

### S0-A — Ramani and Jain, arXiv:2605.29387

- Primary full text: `https://arxiv.org/html/2605.29387`.
- Checked: setup, optimizer definitions, Proposition 2.1, experimental algorithm, fitted-slope protocol, convergence appendix, direct-solve caveat, and stated limitations.
- Field-level result: Proposition 2.1 is explicitly an informal heuristic; experiments fix `D=1000`, use eight finite widths and `T=2000`; Full NG is a direct Cholesky solve whereas other methods are finite iterates; reported exponents are OLS finite-window slopes. The paper itself limits the result to finite-budget optimizer-dependent scaling and says a rigorous proportional resolvent analysis is absent.
- Collision result: direct phenomenon collision, not a theorem collision with R6-P01's corrected population bimeasure boundary.

### S0-B — Volkova et al., arXiv:2602.07712

- Primary full text: `https://arxiv.org/html/2602.07712`.
- Checked: shared-parameter empirical law, quadratic setup, weighted spectral measure, Theorem 6.3, Appendix C exact/asymptotic results, and cited Bach/Kunstner ancestry.
- Field-level result: Theorem 6.3/C.4 treats ordinary GD on a fixed compact quadratic operator. It yields approximation plus optimization phases from one commuting weighted spectral measure; the late finite-dimensional regime is exponential. The empirical LLM law deliberately shares exponents and gives optimizers rescaling factors.
- Collision result: supplies the standard post-bridge Tauberian/filter layer, not the sample-dependent noncommuting random-feature bridge.

## Eight lineage searches

Each lineage used two formulation families, backward ancestor tracing from the closest current paper, a 2025–2026 forward query, closest-primary inspection, and two diverse result batches. “Saturated” below means only that no closer theorem appeared under this preregistered search.

### L1 — weighted spectra, Tauberian transfer, z-transform

- Q1: `weighted spectral measure Tauberian quadratic optimization z-transform exact asymptotic gradient descent source condition`.
- Q2: `Karamata spectral measure gradient descent exact convergence rates heavy ball source eigenvalue weights`.
- Backward batch: classical spectral theorem/Karamata transfer as instantiated by Velikanov–Yarotsky (JMLR 2024) and the weighted-measure representation cited by current quadratic work.
- Forward batch: Bach (2025) z-transform; Kunstner–Bach (2025) GD/sign descent; Volkova et al. (2026).
- Closest theorem: Volkova Theorem 6.3/C.4 and Bach's fixed-quadratic spectral-dimension results.
- Verdict: scalar commuting filter-to-power conversion is known; no noncommuting population test-risk bimeasure theorem found.

### L2 — inverse problems, iterative regularization, early stopping

- Q1: `iterative regularization preconditioned gradient descent spectral filter source condition early stopping learning rates`.
- Q2: `Landweber preconditioned spectral regularization qualification filter source condition learning`.
- Backward batch: Landweber/Showalter/TSVD qualification and source conditions; Herdman–Spies–Temperini (2010).
- Forward batch: Celisse–Wahl discrepancy principle and data-driven spectral-filter stopping; contemporary inverse-problem learning-rate work.
- Closest theorem: Celisse–Wahl oracle inequalities for fixed/random design spectral filters.
- Verdict: filter bias/variance and stopping rules are source-backed, but they assume the relevant kernel/source structure rather than derive the R6 noncommuting sample-dependent edge law.

### L3 — proportional random-feature/kernel learning curves

- Q1: `random features deterministic equivalent learning curve source condition anisotropic test error bilinear resolvent`.
- Q2: `finite time random features gradient flow test error deterministic equivalent learning curve`.
- Backward batch: Mei–Montanari precise proportional random-feature test error; Bordelon–Pehlevan structured-feature SGD learning curves.
- Forward batch: Defilippis–Loureiro–Misiakiewicz dimension-free deterministic equivalents and power-law rates; Latourelle-Vigeant–Paquette correlated Dyson equation; Atanasov–Zavatone-Veth–Pehlevan structured-covariate scaling.
- Closest theorem: Defilippis et al. Theorem 3.3 family for converged RFRR, and the correlated-linearization deterministic equivalent for ridge test error.
- Verdict: converged ridge/random-feature risk and several scaling exponents are known. No inspected result handles the growing-degree finite-time filter `q_{T_N}(p_N(H_N)H_N)` together with the corrected source/test bimeasure at a regular-varying hard edge.

### L4 — source alignment and anisotropic generalization

- Q1: `eigenvector source alignment anisotropic generalization random features population risk preconditioned gradient`.
- Q2: `anisotropic target alignment random features source eigenvector generalization scaling law`.
- Backward batch: kernel learning curves indexed by target projections; exact asymptotic random-feature/ridgeless bias–variance formulas.
- Forward batch: anisotropic structured random features and power-law data KRR (Wortsman–Loureiro 2025).
- Closest theorem: Amari et al. exact preconditioned ridgeless bias–variance comparison and Defilippis et al. target-decay rates.
- Verdict: source alignment is not new. The residual object is the interaction of empirical optimizer filtering, finite-time risk, and noncommuting source/test directions—not alignment itself.

### L5 — covariance preconditioning, natural gradient, whitening, power filters

- Q1: `empirical covariance preconditioned gradient descent natural gradient whitening power preconditioner generalization source condition`.
- Q2: `preconditioned gradient descent source condition population risk faster RKHS follow-up`.
- Backward batch: Amari et al. (ICLR 2021; preprint 2020) general preconditioner asymptotics and RKHS PGD; classical natural-gradient/whitening analyses.
- Forward batch: Yang (2024) PGD with early stopping and sharper nonparametric rate; 2026 optimizer/hyperparameter-scaling results.
- Closest theorem: Amari et al. and Yang's positive improved-rate theorem.
- Verdict: positive cases where a preconditioner changes a learning/sample rate already exist. No matching necessity/prefactor/crossover theorem for the same empirical `p_N(H_N)` class was found. This sharply lowers novelty scope: R6-P01 cannot claim “preconditioning changes exponents” as its contribution.

### L6 — noncommuting bilinear resolvents, MDE/operator-valued methods

- Q1: `noncommuting bilinear resolvent random covariance source alignment two population covariance blocks matrix Dyson equation learning`.
- Q2: `anisotropic local law sample covariance deterministic equivalent bilinear forms hard edge population covariance`.
- Backward batch: Knowles–Yin anisotropic local law for separable sample covariance; matrix Dyson/correlated linearization methods.
- Forward batch: Latourelle-Vigeant–Paquette's random-feature test-error Dyson equation; Fan–Ma–Paquette–Wang (2026) anisotropic local laws for non-separable sample covariance/random features.
- Closest theorem: the 2026 anisotropic local law gives arbitrary-direction resolvent control under cumulant structure; the correlated Dyson paper gives a random-feature test-error deterministic equivalent.
- Verdict: bilinear resolvent control is an established technology. Extending it uniformly to the R6 joint hard-edge/growing-filter/source-weighted setting was not found and is not certified routine. Any Program claim broader than that residual would collide.

### L7 — estimating source-weighted tails, noise, and low-edge behavior

- Q1: `estimate spectral distribution low edge regular variation weighted spectral measure noisy observations minimax`.
- Q2: `data driven estimation source condition spectral exponent kernel ridge regression labels eigenvectors GCV`.
- Backward batch: covariance eigenvalue/eigenfunction estimation and source-condition adaptive spectral filtering.
- Forward batch: Misiakiewicz–Saeed's uniform GCV-to-test-error theorem; 2026 functional-PC lower bounds showing eigengap-dependent difficulty.
- Closest theorem: GCV consistently estimates the risk curve of KRR under spectral concentration, but does not recover a unique source/test bimeasure tail or decide an asymptotic optimizer exponent from finite pilots.
- Verdict: no direct collision; the diagnostic part is a separate, nontrivial identification obligation rather than a standard consequence.

### L8 — 2025–2026 optimizer scaling

- Q1: `optimizer-dependent scaling exponent Muon preconditioning scaling law 2025 2026`.
- Q2: `preconditioned optimizer advantage decays with model size Muon SOAP 2025`.
- Backward batch: fixed-optimizer neural scaling models; power-law quadratic optimization; natural gradient/preconditioned generalization.
- Forward batch: Wen et al. (2025), Qiu et al. (2025), Volkova et al. (2026), Ramani–Jain (2026), and current spectral-capacity reports.
- Closest theorem/experiment: Ramani–Jain is the exact random-feature phenomenon source but its proposition is informal and its optimizer budgets are not compute-matched. Volkova et al. fit shared exponents and prove only a GD quadratic proxy theorem. Wen/Qiu show optimizer gains can decay or persist depending on tuning/scaling.
- Verdict: the empirical question is active and contested; no direct theorem collision was found. The evidence makes fair compute and finite-window separation mandatory.

## Search saturation and limitation

All eight frozen lineages met the recorded two-query/two-batch procedure. The search found several results substantially closer than the Phase 2R6 preliminary screen, especially Amari et al. (ICLR 2021; preprint 2020), Defilippis et al. (2024), Latourelle-Vigeant–Paquette (2023/2026 publication), Yang (2024), and Fan et al. (2026). None was found to state the corrected R6-P01 joint theorem under the same input, optimizer, joint limit, bimeasure, and matching-boundary quantifiers.

This is a collision-screen result only. It does not establish novelty, and it is conditional on the recorded cutoff and formulations.
