# Phase 2R6 Program Pool

**Portfolio status:** unranked generation output.  One program cleared the
generation gates.  It is not selected, not novelty-audited, and not authorized
for kernel execution.  All theorem language below is conjectural.

## R6-P01 — Preconditioned spectral scaling boundary

1. **Program ID:** `R6-P01`.

2. **Working descriptor:** preconditioned spectral scaling boundary.  This is a
   descriptive label, not a coined contribution name.

3. **ML problem:** determine when changing the optimizer changes the asymptotic
   model/compute scaling exponent of prediction error, rather than only a
   finite-scale or multiplicative efficiency factor.

4. **Verified phenomenon:** under matched random-feature experiments,
   preconditioned optimizers have different fitted width exponents from GD
   (`ramani2026optimizerdependence`), whereas matched LLM scaling fits are more
   stable when optimizer differences are represented by rescaling factors with
   shared exponents (`volkova2026robustscalingoptimizers`).  These are verified
   source claims, not a verified contradiction or theorem for the target
   setting.

5. **Why ICLR should care:** scaling exponents determine whether an optimizer's
   advantage compounds or vanishes under scale extrapolation.  Resolving this
   distinction changes how optimizer benchmarks, pilot runs and compute
   forecasts should be interpreted.

6. **One-sentence story:** Existing theory suggests that spectral structure
   fixes neural scaling exponents, but the target would show exactly when an
   optimizer changes the exponent rather than the prefactor because its
   sample-dependent spectral filter changes the low-tail index of the
   label-weighted effective spectrum.

7. **Native input:** a supervised training sample `(X,y)` or random-feature
   design `(F,y)`, the declared optimizer/preconditioner and regularization,
   the model-size/data-size/step schedule, and losses on an ordinary held-out
   sample.

8. **Native learner/model access:** matrix-vector products with the empirical
   Gram matrix and the optimizer's actual preconditioning map; the program may
   analyze GD, clipped power preconditioners and matrix-sign/natural-gradient
   proxies that are explicit functions of this Gram matrix.  Pilot-size
   empirical eigenspectra and label projections are computable from the same
   data.

9. **Explicitly unavailable information:** no population eigenbasis, teacher
   coefficients, test-distribution density, hidden source exponent, oracle
   preconditioner or large-model scaling exponent is supplied to the user.

10. **Formal setting:** begin with proportional Gaussian linear/random-feature
    regression.  Let `n,N,D -> infinity` with declared aspect ratios, population
    covariance/source families regularly varying at the low-spectrum edge, and
    an empirical spectral preconditioner
    `P_N = p_N(F^T F/n)` with clipping that enforces stable iterates.  Train for
    `T_N` steps under a declared compute schedule and measure population square
    loss.  The theorem must distinguish commuting population filters from
    genuinely sample-dependent filters; it cannot infer exponent change from a
    finite log--log fit.

11. **Observable controlling quantity candidate:** for empirical eigenpairs
    `(lambda_j,u_j)` define the label-weighted effective spectral measure

    `nu_hat_{N,P} = sum_j lambda_j |u_j^T y|^2 delta_{lambda_j p_N(lambda_j)}`

    with an explicit noise correction and normalization.  The candidate
    control is its low-edge regular-variation index jointly with the unresolved
    approximation mass.  Both are estimated from Gram/label statistics across
    pilot sizes; the theorem must prove consistency before using them as a
    design rule.  It is not defined from final test error.

12. **Aspirational main-theorem schema:** **ASPIRATIONAL / UNPROVED / NOT
    NOVELTY-AUDITED.**  For every spectral/source family in a stated
    regular-variation class and every stable clipped spectral preconditioner in
    a stated class, the risk under `T_N` steps has a two-term sharp asymptotic

    `R_N(P)-R_* = Theta(N^{-a_app}) + Theta(T_N^{-a_opt(P)})`

    up to explicit slowly varying factors, where `a_opt(P)` is the low-tail
    index of the pushed-forward label-weighted effective spectral measure.
    Consequently, `P` changes the overall scaling exponent iff it changes the
    active minimum of `a_app` and the compute-rescaled `a_opt(P)`; otherwise it
    changes only a prefactor or a crossover scale.  Matching constructions must
    realize all three regimes: exponent change, prefactor-only improvement and
    apparent finite-window exponent change with asymptotically shared exponent.

13. **Exact quantifiers:** the desired theorem is uniform over aspect ratios in
    a compact subset away from zero/infinity, over regularly varying covariance
    and source tails with bounded slowly varying envelopes, and over a declared
    clipped preconditioner class.  Probability is over training/random-feature
    design; the asymptotic is along the fixed declared `(n,N,D,T_N)` sequence.
    The iff statement is pointwise in a particular optimizer pair but uniform
    over the problem class.  It does **not** quantify over arbitrary positive
    definite matrices, arbitrary neural networks or unobserved LLM training
    pipelines.

14. **Target-theorem type:** Type B (matching boundary) plus Type D
    (explanation reversal).

15. **Structural theorem component:** a deterministic-equivalent theorem maps
    covariance/source/preconditioner regular variation to the low-edge index of
    the sample-dependent effective spectral measure, including a criterion for
    when empirical preconditioning preserves versus changes that index.

16. **Positive/upper component:** a sharp risk upper bound with the same power
    and slowly varying order as the deterministic equivalent in the
    exponent-changing and prefactor-only regimes.

17. **Negative/lower/impossibility component:** matched source/covariance
    families establish the lower rate; a separate indistinguishable-finite-fit
    family shows that no bounded range of model sizes can certify an asymptotic
    exponent change without a tail regularity assumption.

18. **ML design or interpretation consequence:** pilot studies should report
    the label-weighted effective spectral tail and predicted crossover, and
    should call an optimizer improvement “exponent-changing” only when the
    fitted regime is supported by that diagnostic; otherwise forecasts should
    use optimizer-specific prefactors.

19. **Why the result would be surprising:** it would make both current
    explanations correct in different, sharply separated regimes and show that
    whitening can either alter or preserve the exponent depending on source
    alignment and compute scaling—not simply “better conditioning means a
    steeper law.”

20. **Closest primary work:** `ramani2026optimizerdependence` (direct phenomenon
    and informal proposition), `volkova2026robustscalingoptimizers` (shared-
    exponent optimizer law and quadratic spectral theorem),
    `maloney2022solvablescaling`, `bahri2021explainingscaling`, and
    `bordelon2024dynamicalscaling` (random-feature/scaling ancestors).

21. **Exact residual difference:** the first current source does not prove its
    exponent proposition or give necessity/prefactor regimes; the second proves
    a GD quadratic decomposition and empirically imposes shared exponents, but
    does not characterize sample-dependent preconditioners.  The ancestors fix
    or omit the optimizer.  The target asks for a matching iff phase boundary
    and finite-window impossibility under a single native model.

22. **Why the difference matters:** an empirical exponent shift and an imposed
    shared-exponent fit prescribe opposite large-scale extrapolations.  A
    theorem that only improves convergence constants would not resolve this
    decision.

23. **Central nonstandard bridge:** control the low-edge regular variation of a
    *label-weighted, sample-dependent, preconditioned random-feature resolvent*.
    The obstacle is not diagonalizing a fixed quadratic: empirical eigenvectors,
    source energy and the preconditioner co-vary.

24. **Why remaining steps would be standard or source-backed:** once the sharp
    effective-tail law is available, spectral-filter bias/optimization
    decomposition, Tauberian conversion to powers, concentration around the
    deterministic equivalent and compute-schedule minimization have direct
    templates in the closest scaling and random-matrix sources.  The negative
    finite-window pair is a standard regular-variation construction.  No new
    representation or systems theorem is part of the claim.

25. **Single- versus double-breakthrough audit:** one central bridge remains:
    the sample-dependent effective-tail theorem.  Transfer to full LLMs is not
    promised and therefore is not a hidden second breakthrough.  If reviewers
    require a full feature-learning or transformer theorem for acceptance, the
    current program fails rather than adding that obligation.

26. **Bounded proof kernel:** without running it, analyze two nested families.
    `K1` is a commuting infinite sequence with
    `lambda_i ~ i^{-(1+s)}`, source energy `theta_i^2 ~ i^{-b}`, clipped
    `p(lambda) ~ lambda^{-q}`, and `T_N ~ N^chi`; derive exact powers and all
    active-min regimes.  `K2` is one proportional two-block Gaussian family in
    which the empirical preconditioner and population source basis do not
    commute; derive the deterministic-equivalent fixed-point system and decide
    whether K1's controlling index survives.  K1 alone is not a positive
    certificate.

27. **Kernel positive certificate:** a proved K1 phase diagram **and** a proved
    K2 deterministic equivalent whose low-edge index is governed by the same
    observable effective measure, with at least one exponent-changing and one
    prefactor-only pair.  Numerical agreement is insufficient.

28. **Kernel negative certificate:** any exact K1 counterexample to the iff
    schema; or a K2 pair with the same candidate effective-tail index but
    different risk exponents; or proof that K2 already requires an additional
    independent eigenvector/source representation theorem not supplied by the
    central bridge.

29. **Why the kernel changes program allocation:** the program is valuable
    only if the exponent/prefactor boundary survives beyond a commuting
    diagonal calculation.  K2 directly decides that survival before investment
    in general resolvent machinery.

30. **Kernel terminability:** K1 has explicit regularly varying sums and
    two-sided asymptotic comparison.  K2 has a fixed two-block covariance,
    fixed aspect ratios and a finite system of Stieltjes-transform equations.
    Positive and negative certificates are analytic; failure to solve or a
    numerical non-hit is inconclusive, never evidence.

31. **Strongest counterexample route:** construct two source orientations with
    identical empirical eigenvalue tails and optimizer spectra but different
    eigenvector overlap with low-variance target signal.  If the proposed
    label-weighted statistic cannot separate them from native data, the
    observable characterization fails.

32. **Assumptions and realism:** proportional random-feature/linear regression,
    regular variation, square loss, spectral preconditioners and stable clipping
    are idealized but standard explanatory models for scaling.  The scope is a
    theorem about when spectral optimizer mechanisms can change exponents, not
    a direct law for transformers.

33. **Assumption-removal opportunity:** after a kernel signal, first relax exact
    power tails to second-order regular variation, then allow finite-rank spikes
    and noise; feature learning is a separate future direction and cannot be
    required for the minimum paper.

34. **CPU/symbolic validation:** symbolic asymptotics for K1; high-precision
    quadrature/root solving for the finite K2 fixed-point system; CPU random-
    feature simulations solely as sanity checks.  No GPU experiment is needed
    to establish the minimum theorem stack.

35. **Minimum full-paper contribution stack:** (i) the effective-tail
    structural theorem; (ii) matching risk upper/lower rates; (iii) the sharp
    exponent/prefactor/crossover phase diagram; (iv) the finite-window
    nonidentification result; (v) a data-defined diagnostic with a consistency
    guarantee; and (vi) small synthetic confirmation.  Removing (i)--(iv)
    drops below the bar.

36. **If the strongest theorem is false:** the same exact counterexample family
    can show that no eigenvalue-only or empirical preconditioning diagnostic
    determines scaling exponents because source--eigenvector alignment is
    indispensable.  That negative must include an indistinguishable native-data
    pair or a sharp lower bound; a failed derivation is not a paper.

37. **Direct-collision risk:** medium-high.  The closest workshop paper names
    the phenomenon and calls for a closed form.  The program survives only
    because no inspected primary theorem gives the sample-dependent iff
    boundary, negative families or observable diagnostic.  This is preliminary
    collision screening, not novelty credit.

38. **Historical non-reopening map:** distinct from G07 (no compatible MDP or
    selector), R2-G01 (no routing proxy), R2-G02 (no sequence-history
    sufficiency), R2-G03 (no affine order commutator), R4-O01 (no finite-
    precision separatrix), and all R5 local calculations.  The mathematical
    object is a regularly varying label-weighted preconditioned resolvent and
    the paper target is an exponent/prefactor boundary.

39. **Most dangerous Reviewer-2 objection:** “This merely rigorizes an informal
    proposition in a 2026 workshop paper inside a random-feature toy model, and
    the observable statistic cannot recover population source alignment.”  A
    successful paper must answer with a necessary-and-sufficient boundary, the
    shared-exponent negative regimes, native-data consistency, and a
    noncommuting kernel; otherwise the objection is fatal.

40. **Kill conditions:** direct theorem collision; K1 contradicts the schema;
    K2 shows the candidate index is insufficient; native consistency requires
    hidden teacher/population access; the main result collapses to a fixed
    diagonal quadratic/Tauberian corollary; a full feature-learning or LLM
    breakthrough becomes necessary for the paper floor; or the strongest
    negative lacks an indistinguishable pair/matching lower statement.

41. **Evidence confidence:** high that the empirical/source tension is real;
    medium that no direct theorem appeared in the preliminary screen; low-to-
    medium that the central bridge is true.  No novelty or feasibility claim is
    made beyond generation plausibility.

42. **Generation disposition:** `CLEARS G1--G12 FOR AN UNRANKED ROUND-6 PROGRAM
    POOL — NOT SELECTED; KERNEL NOT AUTHORIZED`.

## Gate audit for R6-P01

| Gate | Generation finding |
|---|---|
| G1 | Scaling extrapolation under optimizer choice is an active ML design question. |
| G2 | Inputs are training data, optimizer and compute schedule; hidden population objects are explicitly unavailable. |
| G3 | Target is a matching Type B/D boundary, not an isolated exponent fit. |
| G4 | Noncommuting sample-dependent resolvent/source alignment prevents reduction to a fixed matrix identity. |
| G5 | Only the effective-tail bridge is nonstandard; full LLM transfer is excluded. |
| G6 | K2 decides whether the K1 mechanism survives the first noncommuting case. |
| G7 | Exact analytic positive/negative certificates are preregistered; non-hit is inconclusive. |
| G8 | Failure can yield an eigenvalue-only impossibility with a native indistinguishable pair. |
| G9 | No direct iff/matching theorem found; collision risk remains medium-high and uncredited. |
| G10 | Regular variation and random features are explicit explanatory assumptions, not hidden oracle access. |
| G11 | Kernel and minimum theorem are symbolic/CPU-scale. |
| G12 | Acceptance sentence is the resolution of exponent-versus-prefactor forecasts under one native model; “workshop rigorization” remains the fatal review risk to test in Tournament. |

## Pool count

- Complete retained Program Cards: **1**.
- Ranked Programs: **0**.
- Selected Programs: **0**.
- Authorized kernels: **0**.
