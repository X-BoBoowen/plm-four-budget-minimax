# NORMGAP-K0 source ledger

## Governing source

### S0 — Moitra, Risteski, Rohatgi (2026)

- Work: *Steering diffusion models with quadratic rewards: a fine-grained
  analysis*, COLT 2026.
- Primary: <https://proceedings.mlr.press/v336/moitra26a.html>
- Local full text: `tmp/pdfs/moitra26a.pdf`, SHA-256
  `24C4840DAEE2FCBD49F064C8AF15B5CF4D9ADA6BF0D5360614AE36ACA78D77DF`.
- Inspected: Assumptions 2.2--2.3, Theorem 2.4, Theorem 4.1, Definition 4.2,
  Lemma 4.3, Theorem 4.1 proof, Appendices B and C, and the norm caveat.
- Controlling fact: Theorem 4.1 uses
  `A_w=-(d+5)ww^T` and explicitly does not exclude runtime polynomial in
  `||A||_2`.

## Additional primary full texts (9/12)

### S1 — Koehler, Lee, Risteski (2022)

- Work: *Sampling Approximately Low-Rank Ising Models: MCMC meets
  Variational Methods*.
- Primary: <https://arxiv.org/abs/2202.08907>
- Local SHA-256:
  `D3BCC27B524B5FB7B5777645A718AB2621861CBC249041D0A77278E9D090AE33`.
- Inspected: Theorems 1.1, 1.2/H.1 and Appendix H proof.
- Finding: the negative rank-one hardness ancestor is
  `exp(-beta n <a,sigma>^2)` and also uses unrestricted integer magnitudes;
  its general algorithm is exponential in negative spectral mass.  It does not
  close the polynomial-norm arbitrary-base gap.

### S2 — Bruna, Han (2024)

- Work: *Posterior Sampling with Denoising Oracles via Tilted Transport*.
- Primary: <https://arxiv.org/abs/2407.00745>
- Local SHA-256:
  `53370A55E75127ADAEF6DA8F8E9573926C25821583343950A8404B08A047DF06`.
- Inspected: posterior quadratic-tilt formulation, Fact 2 score/denoising
  oracle for the cube, Fact 3, Proposition 4, and surrounding proof route.
- Finding: generic Ising/posterior hardness and smooth-prior transfer do not
  isolate rank one with polynomial norm.

### S3 — Gupta, Jalal, Parulekar, Price, Xun (2024)

- Work: *Diffusion Posterior Sampling is Computationally Intractable*, ICML
  2024.
- Primary: <https://proceedings.mlr.press/v235/gupta24a.html>
- Local SHA-256:
  `168ED7F657C3C263113B1C26D23206BE79389B691BB8CB86CB7EC66D7A68F421`.
- Inspected: Definitions 1.2--1.6, Theorems 1.4 and 1.7--1.9, and the lower-
  bound assembly.
- Finding: cryptographic posterior hardness uses a multi-measurement linear
  inverse problem and a well-modeled/approximate-score setting.  It does not
  imply the frozen exact-score, rank-one reward theorem; importing the hard
  circuit base without score simulation would fail the NORMGAP oracle gate.

### S4 — Xun, Gupta, Price (2025)

- Work: *Posterior Sampling by Combining Diffusion Models with Annealed
  Langevin Dynamics*, NeurIPS 2025.
- Primary: <https://proceedings.neurips.cc/paper_files/paper/2025/hash/6e3ff2de49f4aeed92472e822d786fcc-Abstract-Conference.html>
- Local SHA-256:
  `FFC6D1D6722BDC1A2DB3BDB216F1AE6A433DE1DDAD7355C8CCCB37E4223A4A1F`.
- Inspected: Assumption 1 and Theorems 1.1--1.2.
- Finding: positive algorithms assume global/local log-concavity and address
  a linear-measurement posterior.  They are not arbitrary-base rank-one
  steering algorithms.

### S5 — Dandapanthula, Boffi (2026)

- Work: *Are we really tilting? The mechanics of reward guidance in flow and
  diffusion models*.
- Primary: <https://arxiv.org/abs/2606.02884>
- Local SHA-256:
  `B30F493C3DF788CD6988BA3DCD95E8A2A88FA168CD0A6C80D0A3D3276B386EF3`.
- Inspected: exact Doob transform setup, finite-particle plug-in object, related
  work, and Gaussian/quadratic theorem statements.
- Finding: analyzes estimator bias and reward hacking, not worst-case exact
  steering complexity; it cites rather than closes the source hardness gap.

### S6 — Xun, Price (2026)

- Work: *Query Lower Bounds for Diffusion Sampling*.
- Primary: <https://arxiv.org/abs/2604.10857>
- Local SHA-256:
  `ED91DBEDB1A00A3A76B82C8A0670FF40EA122BAAE2ED14C574617188A13D2764`.
- Inspected: Definition 1.1, Assumptions 1--2, Theorems 1.2--1.3, formal
  parameterized theorem and fixed-noise construction.
- Finding: its lower bound is for polynomially `L_p`-accurate score estimates,
  not the exact true-score oracle frozen here.  It is a model-level near
  collision, not a theorem collision.

### S7 — Mikulincer, Sohn (2025)

- Work: *Fast mixing in Ising models with a negative spectral outlier via
  Gaussian approximation*.
- Primary: <https://arxiv.org/abs/2512.22803>
- Local SHA-256:
  `33EA250E85DF68E422D3F49183724E1E099734C69A98DDC63918ABA40EDDC7AC`.
- Inspected: Theorem 1 and its assumptions/discussion.
- Finding: proves `O(n log n)` Glauber mixing for a structured Ising class
  containing a negative rank-one term in the stated `beta<=n^(1-epsilon)`
  regime.  It reinforces tractability of substantial cube subfamilies but is
  not an algorithm for arbitrary score-oracle bases.

### S8 — Karp (1972)

- Work: *Reducibility Among Combinatorial Problems*.
- Primary DOI: <https://doi.org/10.1007/978-1-4684-2001-2_9>
- Local full text: `tmp/pdfs/normgap/karp72.pdf`.
- Use: historical NP-completeness lineage only.  The current DP and weak/strong
  distinction are not outsourced to this scanned source.

### S9 — Horowitz, Sahni (1974)

- Work: *Computing Partitions with Applications to the Knapsack Problem*.
- Primary DOI: <https://doi.org/10.1145/321812.321823>
- Local full text: `tmp/pdfs/normgap/horowitz74.pdf`.
- Use: historical partition/knapsack algorithm lineage only.  NORMGAP's exact
  Gibbs-message DP and error proof are independent.

## Evidence policy

Only statements matched to inspected theorem/proof fields receive source
credit.  Search non-hits and inaccessible mirrors receive none.  No source
located by the cutoff states the desired arbitrary-base, polynomial-norm,
rank-one NSD exact-score lower bound or a matching universal algorithm.

