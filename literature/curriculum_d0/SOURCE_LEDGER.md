# CURRICULUM-D0 primary-source ledger

Every entry reports the requested fields in this order: model; optimizer; order
protocol; initialization; activation assumptions; theorem; local/global;
finite/infinite time; representation metric; proof mechanism; mathematical
ancestor; relation to F1/F2/F3.

## D0-S01 — Kunin et al. (2025), *Alternating Gradient Flows*

- **Full text:** https://arxiv.org/pdf/2506.06489
- **Fields:** general two-layer networks; gradient flow/AGF; no sample-order
  comparison; vanishing small initialization; origin-passing activations,
  including ReLU; AGF predicts dormant-feature utility order and is proved to
  converge to GF only in selected diagonal-linear settings; global trajectory
  description but setting-dependent proof; infinite time/vanishing-scale;
  active/dormant features and loss drops; singular perturbation plus
  saddle-to-saddle dynamics; ancestor is fast-slow dynamical systems; closest
  collision for F2 and an important warning that the nonlinear-ReLU lift remains
  open, with no deterministic curriculum theorem or F3 probability boundary.

## D0-S02 — Boursier and Flammarion (2025), *Early Alignment Is a Two-Edged Sword*

- **Full text:** https://jmlr.org/papers/volume26/24-1523/24-1523.pdf
- **Fields:** finite two-layer ReLU regression; gradient flow; full-batch, no
  order; small balanced initialization; ReLU directional geometry; early
  alignment can induce sparsity and an explicit overparameterized spurious
  stationary outcome; early-to-global negative example; continuous/infinite
  time; neuron directions and terminal loss; cone geometry and phase analysis;
  ancestor is piecewise-smooth gradient flow; collides with generic F2 claims
  that gate geometry alone is new and with F3 claims based only on alignment.

## D0-S03 — Luo et al. (2026), *How Learning Rate Decay Wastes Your Best Data*

- **Full text:** https://arxiv.org/pdf/2511.18903
- **Fields:** curriculum LLM experiments plus a two-dimensional quadratic;
  SGD/GD; ascending, descending and random quality order; standard model
  initialization; fixed features in the theorem; LR decay reweights data timing
  and can erase curriculum gains; global quadratic statement; finite schedules;
  loss/performance, not feature representation; weighted exposure and matrix
  products; ancestor is incremental quadratic optimization; direct S1/S5
  baseline for F1 and cannot explain endogenous gates in F2/F3.

## D0-S04 — Elgaar and Amiri (2026), *Curriculum Learning for LLM Pretraining*

- **Full text:** https://arxiv.org/pdf/2601.21698
- **Fields:** 14M--1B language models; one-epoch pretraining; linguistic
  curriculum directions; ordinary random initialization; nonlinear networks but
  no activation theorem; empirical phase timing, stability and scale trends;
  global empirical trajectories; finite time; latent-phase and output metrics;
  measurement/audit rather than proof; ancestor is exposure timing and
  saturation; supports phenomenon nativeness but supplies no F1--F3 theorem and
  is outside the chosen small-model envelope.

## D0-S05 — Koloskova et al. (2024), *Incremental Gradient for Non-Convex Smooth Functions*

- **Full text:** https://arxiv.org/pdf/2305.19259
- **Fields:** arbitrary smooth finite sums; incremental/single-shuffle/random-
  reshuffle SGD; arbitrary index sequences; arbitrary start; globally smooth
  components (unlike ReLU gates); convergence rates via sequence correlation;
  global optimization bound; finite iterations; gradient norm; chunked
  correlation control; ancestor is stochastic approximation; absorbs F1 if its
  result is only noncommuting smooth branch maps, but cannot express a kink event.

## D0-S06 — Tian (2017), *Analytical Formula of Population Gradient*

- **Full text:** https://proceedings.mlr.press/v70/tian17a/tian17a.pdf
- **Fields:** two-layer bias-free ReLU teacher/student under spherical Gaussian
  input; population GD; no curriculum; small/random and symmetric starts;
  exact population gates; analytic gradient, critical manifolds and spontaneous
  symmetry breaking; local and selected global results; infinite-time
  population dynamics; alignment/permutation; rotational integration plus
  Lyapunov arguments; ancestor is equivariant dynamical systems; close F3
  collision unless curriculum coupling changes the transverse dynamics.

## D0-S07 — Tian (2020), *Student Specialization in Deep Rectified Networks*

- **Full text:** https://proceedings.mlr.press/v119/tian20a/tian20a.pdf
- **Fields:** finite-width teacher/student ReLU or leaky-ReLU networks; SGD/GD;
  no order theorem; generic start plus data augmentation; activation regions and
  observers; small per-sample gradient implies lowest-layer specialization with
  polynomial sample complexity; terminal/global conditional statement; finite
  sample, asymptotic optimization; neuron-to-teacher alignment; linear
  independence of ridge functions and recursive gradients; ancestor is
  identifiability; supplies a closest F2 “observer/access” object, but its
  conclusion assumes near stationarity and does not characterize curriculum
  reachability.

## D0-S08 — Chizat and Bach (2020), *Implicit Bias of Wide Two-Layer Networks*

- **Full text:** https://proceedings.mlr.press/v125/chizat20a/chizat20a.pdf
- **Fields:** infinitely wide homogeneous two-layer networks with logistic loss;
  gradient flow; no sample order; infinitesimal/balanced scaling; ReLU
  homogeneity; convergence direction to a function-space max-margin solution;
  global asymptotic; infinite time/width; variation-norm margin; Wasserstein
  gradient-flow duality; ancestor is max-margin convex duality; motivates
  representation consequences but differs from the frozen squared-loss,
  finite-width curriculum envelope and cannot rescue F1--F3 by loss switching.

## D0-S09 — Boursier, Pillaud-Vivien and Flammarion (2022), *Orthogonal Inputs*

- **Full text:** https://arxiv.org/pdf/2206.00939
- **Fields:** shallow ReLU square-loss regression on orthogonal inputs; gradient
  flow; full-batch; small initialization; exact ReLU gates; zero-loss convergence,
  early alignment and variation-norm bias; global in the special geometry;
  infinite time; alignment and function norm; decoupled orthogonal dynamics;
  ancestor is saddle-to-saddle flow; strong F2/F3 specialization ancestor, but
  no finite samplewise order comparison.

## D0-S10 — Lu et al. (2019), *Dying ReLU and Initialization*

- **Full text:** https://arxiv.org/pdf/1903.06733
- **Fields:** deep randomly initialized ReLU networks; initialization analysis,
  not training-order optimization; none; symmetric versus asymmetric random
  starts; dead units output zero; depth-asymptotic death probability and an
  initialization remedy; global initialization event; finite depth bounds and
  depth limit; dead/alive probability; probabilistic recursion; ancestor is
  branching/product probability; establishes dead-ReLU nativeness but would
  trigger S4 for an F3 boundary based only on independent coverage.

## D0-S11 — Lai et al. (2026), *ReLU Activation and Implicit Bias*

- **Full text:** https://arxiv.org/pdf/2603.04895
- **Fields:** shallow squared-loss ReLU regression with high-dimensional random
  data; GD; full-batch, no order; random features/starts; gates stabilize with
  high probability; approximate minimum-norm implicit bias with
  $\Theta(\sqrt{n/d})$ gap; global high-probability; finite dimensions and
  infinite-time limit; prediction coefficients and terminal solution; primal-
  dual trajectory control; ancestor is high-dimensional concentration; S5
  warning that once gates stabilize, F1 collapses to a fixed-feature account.

## D0-S12 — Vardi, Yehudai and Shamir (2021), *Single Neuron with Bias*

- **Full text:** https://proceedings.neurips.cc/paper_files/paper/2021/file/f0f6cc51dacebe556699ccb45e2d43a8-Paper.pdf
- **Fields:** one biased ReLU teacher/student; population GD/GF; no order;
  random or constrained initialization; explicit convention at the kink;
  positive-measure flat dead regions, failure cases, critical-point
  characterization and conditional convergence; local and global branches;
  infinite time; loss and direction; geometry/algebra of active supports;
  ancestor is nonsmooth optimization; directly informs F2 positive-measure death
  but lacks curriculum-dependent revival.

## D0-S13 — Bazille et al. (2016/2018), *Bounded Reachability for Piecewise-Affine Systems*

- **Full text:** https://arxiv.org/pdf/1601.05353
- **Fields:** rational piecewise-affine discrete systems; exact reachability, no
  optimizer or curriculum; given rational start/regions; explicit polyhedral
  guards; bounded-time region reachability is NP/coNP-complete and bounded
  precision is PSPACE-complete; global decision problem; bounded time; reachable
  set; reductions to computation/linear constraints; ancestor is hybrid-system
  verification; forces F2 to add an ML theorem beyond generic reachability.

## D0-S14 — Jarvis et al. (2025), *Make Haste Slowly*

- **Full text:** https://arxiv.org/pdf/2503.06181
- **Fields:** finite feature-learning ReLU networks and gated deep-linear
  surrogates; full-batch GD; no curriculum; tiny initialization; gates are fixed
  or copied from a ReLU trajectory in the tractable reduction; exact/simulated
  dynamics for structured contextual tasks and mixed selectivity; global for the
  constructed tasks; continuous training; node reuse/mixed-selective features;
  gated path correlation and neural-race reduction; ancestor is deep-linear
  dynamics; a direct collision for F1/F2 if gates are treated as supplied rather
  than endogenously reached.

## D0-S15 — Saglietti, Mannelli and Saxe (2022), *Analytical Theory of Curriculum Learning*

- **Full text:** https://arxiv.org/pdf/2106.08068
- **Fields:** high-dimensional sparse teacher/student perceptron; online and
  batch learning; easy/hard phases; random start; no ReLU activation-access
  mechanism; curricula modestly accelerate learning and require explicit priors
  for large terminal benefit; global state evolution; finite schedule with
  high-dimensional limit; overlaps/generalization error; statistical-mechanics
  order parameters; ancestor is mean-field state evolution; confirms curriculum
  nativeness but does not cover F1--F3's finite ReLU gates.

## D0-S16 — Tinaz, Xie and Soltanolkotabi (2026), *When Both Layers Learn*

- **Full text:** https://arxiv.org/pdf/2606.04476
- **Fields:** jointly trained two-layer ReLU fitting a linear Gaussian target;
  full-batch GD; no order; moderately small specially signed random
  initialization; both layers train; alignment/growth/refinement and linear-rate
  recovery with $n=O(d)$; global high probability under its initialization;
  finite burn-in plus infinite-time convergence; hidden directions and terminal
  predictor; trajectory control and uniform concentration; ancestor is
  non-strict-saddle avoidance; confirms the common envelope is source-native and
  makes F3 vulnerable to existing width/sign-coverage arguments.

## D0-S17 — Safran and Shamir (2020), *How Good Is SGD with Random Shuffling?*

- **Full text:** https://arxiv.org/pdf/1908.00045
- **Fields:** smooth strongly convex finite sums; constant-step SGD; single and
  repeated random permutations; arbitrary start; no gates; matching/lower rates
  separating shuffle protocols; global; finite passes; optimization error;
  quadratic hard instances; ancestor is noncommuting affine products; absorbs
  any F1 claim whose sole content is order-sensitive branch composition.

## D0-S18 — Gürbüzbalaban, Ozdaglar and Parrilo (2019), *Why Random Reshuffling Beats SGD*

- **Full text:** https://arxiv.org/pdf/1510.08560
- **Fields:** convex/strongly convex finite sums; random-reshuffling incremental
  gradients; fresh permutation per cycle; arbitrary start; smooth components;
  improved asymptotic rates and cycle-error decomposition; global; many cycles;
  objective error; dependent-noise decomposition/Polyak averaging; ancestor is
  stochastic approximation; foundational S1 ancestor for F1.

## D0-S19 — Grigsby, Lindsey and Rolnick (2023), *Hidden Symmetries of ReLU Networks*

- **Full text:** https://arxiv.org/pdf/2306.06179
- **Fields:** parameter-to-function map of feedforward ReLU networks; no
  optimizer/order; static parameters; exact ReLU permutation/scaling and hidden
  symmetries; positive-measure parameter sets with only standard symmetries for
  broad architectures; static/global geometry; not temporal; functional
  dimension/equivalence; algebraic and polyhedral geometry; ancestor is group
  actions; tells F3 to compare functions, not parameter permutations.

## D0-S20 — Arjevani and Field (2022), *Annihilation of Spurious Minima*

- **Full text:** https://arxiv.org/pdf/2210.06088
- **Fields:** Gaussian teacher/student two-layer ReLU square loss; landscape
  analysis, not curriculum training; width changes; symmetric targets and
  perturbations; increasing width turns some symmetric spurious minima into
  saddles; local landscape with family-level statements; static/infinite
  population; loss and Hessian isotypic spectra; representation theory,
  interlacing and Puiseux expansions; ancestor is equivariant bifurcation; a
  strong F3 collision for width/symmetry claims without order-coupled dynamics.

