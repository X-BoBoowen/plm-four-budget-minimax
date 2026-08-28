# ALS-CORE-K0 source ledger

| ID | Primary source | Public locator | Role | Same-object status |
|---|---|---|---|---|
| ALS-S01 | Arvanitakis, Srinivas, Vijayaraghavan, *Open Problem: How much overparametrization is needed for ALS in tensor decomposition?*, COLT 2026 | https://proceedings.mlr.press/v336/arvanitakis26a.html | controlling question, smoothed model, random-factor subcase, upper/lower bar | authority source; explicitly open |
| ALS-S02 | Arvanitakis, Srinivas, Vijayaraghavan, *Guarantees for Alternating Least Squares in Overparameterized Tensor Decompositions*, NeurIPS 2025 | https://papers.neurips.cc/paper_files/paper/2025/hash/70791f20a907b7f7cb2ad8ade32486b2-Abstract-Conference.html | `O(r^2)` theorem, exact parallel algorithm, proof mechanism, experiments | closest; schedule mismatch |
| ALS-S03 | NeurIPS 2025 supplementary code and appendix | proceedings supplemental link from ALS-S02 | exact experimental sequential implementation and dependencies | public executable source anchor, not theorem |
| ALS-S04 | TensorLy 0.9.0 official distribution | https://pypi.org/project/tensorly/0.9.0/ | exact `parafac` code path and defaults | frozen implementation dependency |
| ALS-S05 | Wang, Wu, Lee, Ma, Ge, *Beyond Lazy Training for Over-Parameterized Tensor Decomposition*, NeurIPS 2020 | https://arxiv.org/abs/2010.11356 | closest overparameterized iterative-theory ancestor | gradient method; no collision |
| ALS-S06 | Sharan, Valiant, *Orthogonalized ALS*, ICML 2017 | https://proceedings.mlr.press/v70/sharan17a.html | random-init recovery for modified ALS; failure motivation | orthogonalization changes algorithm |
| ALS-S07 | Ge, Ma, *On the Optimization Landscape of Tensor Decompositions*, 2017 | https://arxiv.org/abs/1706.05598 | random overcomplete landscape comparison | fourth-order gradient ascent |
| ALS-S08 | Anandkumar et al., *Tensor Decompositions for Learning Latent Variable Models*, JMLR 2014 | https://jmlr.org/papers/v15/anandkumar14b.html | orthogonal tensor power/deflation benchmark | different algorithm/model |
| ALS-S09 | Uschmajew, *Local Convergence of the Alternating Least Squares Algorithm for Canonical Tensor Approximation*, SIMAX 2012 | https://doi.org/10.1137/110843587 | vanilla CP-ALS local convergence | local basin only |
| ALS-S10 | Rudelson, *Row products of random matrices*, 2011 | https://arxiv.org/abs/1102.1947 | random product-matrix singular values | possible tool, not dynamics theorem |
| ALS-S11 | Tang, Chhor, Klopp, Zhang, *Revisit CP Tensor Decomposition: Statistical Optimality and Fast Convergence*, 2025 | https://arxiv.org/abs/2505.23046 | current ALS convergence comparator | good/TASD initialization; no collision |
| ALS-S12 | Author public slides for ALS-S02 | https://vaidehi8913.github.io/static/media/slides-ASV25.ef8d1e17a8e91320ec39.pdf | schedule and empirical threshold clarification | secondary author evidence only |

## Ledger verdict

No source in the ledger supplies the frozen K0 theorem. ALS-S01/S02/S03 make the unresolved distinction especially explicit: quadratic parallel/Jacobi theory versus subquadratic but unexplained sequential behavior. `NOT NOVELTY-AUDITED` remains the correct status.
