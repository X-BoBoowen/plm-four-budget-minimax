# ALS-HADAMARD-K1 primary-source ledger

| ID | Primary source | Persistent identity | Used for | Collision status |
|---|---|---|---|---|
| AH-S01 | Uschmajew, 2012, *Local Convergence of the ALS Algorithm for Canonical Tensor Approximation* | DOI `10.1137/110843587` | closest CP-ALS local theorem | adjacent; stronger Hessian-mod-scaling hypothesis does not cover extra overcomplete kernel |
| AH-S02 | Oseledets, Rakhuba, Uschmajew, 2022/2023, *Local convergence of alternating low-rank optimization methods with overrelaxation* | arXiv `2111.14758v2` | PSD Hessian, quotient, SOR derivative | closest mechanism; matrix/TT, not K1 CP object |
| AH-S03 | Yang, 2023, *On global convergence of ALS for tensor approximation* | DOI `10.1007/s10589-022-00428-1` | partial-Hessian/global convergence lineage | no normal-manifold classification |
| AH-S04 | Hu, Iwen, Needell, Wang, 2025, *Convergence of the ALS algorithm for CP tensor decompositions* | arXiv `2505.14037v1` | current orthogonal/incoherent CP-AltLS theorem | exact recovery regime, not overcomplete positive loss |
| AH-S05 | Chen, Li, Lu, 2020, *Tensor Ring Decomposition: Optimization Landscape and One-loop Convergence of ALS* | DOI `10.1137/19M1270689` | explicit positive-loss spurious local minimum analogue | different tensor-ring format and ALS subproblems |
| AH-S06 | Ge, Ma, 2022, *On the Optimization Landscape of Tensor Decompositions* | DOI `10.1007/s10107-020-01559-1`; arXiv `1706.05598` | random overcomplete landscape | different objective/algorithm |
| AH-S07 | Wang, Wu, Lee, Ma, Ge, 2020, *Beyond Lazy Training for Over-parameterized Tensor Decomposition* | arXiv `2010.11356`; NeurIPS 2020 | overparameterized dynamics | regularized gradient with reinitialization, not ALS |
| AH-S08 | Song, Shen, Shi, 2017, *Block Coordinate Descent Only Converge to Minimizers* | arXiv `1710.09047` | nonisolated block-gradient critical sets | block gradient/mirror/proximal maps, not exact ALS |
| AH-S09 | de Silva, Lim, 2008, *Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem* | DOI `10.1137/06066518X` | degeneracy/ill-posedness lineage | K1 Grams are uniformly nonsingular locally |
| AH-S10 | Hu, Ye, 2026, *Generic Linear Convergence for Algorithms of Nonlinear Least Squares over Smooth Varieties* | DOI `10.1287/moor.2025.1060` | current smooth-variety convergence | generic partially orthogonal setting; no K1 singular CP fiber |
| AH-S11 | Sharan, Valiant, 2017, *Orthogonalized ALS: A Theoretically Principled Tensor Decomposition Algorithm for Practical Use* | PMLR `v70/sharan17a` | post-signal orthogonal-tensor algorithm neighbor | changes vanilla ALS by orthogonalization; no positive-loss fixed manifold |

The ledger records a bounded theorem-lineage audit. No source non-hit is
assigned novelty credit.

The terminal-7 post-signal pass rechecked AH-S01--AH-S05, AH-S10, and AH-S11
against the complete normal-spectrum statement. It found no direct
theorem-level collision and assigns no novelty, priority, lower-bound, or paper
credit.
