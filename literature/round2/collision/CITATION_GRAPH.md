# Phase 1R2.5 Citation and Formulation Graph

## Reading convention

An arrow means a verified citation, a direct formulation dependency, or a
standard mathematical reduction.  It does not mean that two papers share the
same theorem merely because their terminology overlaps.  `P` denotes an
archival peer-reviewed source, `R` a primary preprint, and `M` a routing-only
metadata/abstract record.  Closing claims below rely on `P`/`R` full text and a
specific definition, theorem, construction or protocol locus.

## R2-G01 — routing proxy, intervention and functional response

```text
Expert Choice routing [P, NeurIPS 2022]
  -> defines expert-side capacity/load balancing
  -> Hu et al., counterfactual expert intervention [P, ACL 2026]
  -> Ternovtsii--Bilak, geometric routing/control [R, 2026]

Qiu et al., demons in the detail [P, ACL 2025]
  -> routing/load-balancing scope changes specialization
  -> Guo et al., specialization objectives [P, NeurIPS 2025]

Engmann et al., proxy-versus-ablation analysis [R, 2026]
  <-> Yoon et al., token-conditional routing effects [R, 2026]
  <-> Salomone et al., preregistered causal modularity audit [R, 2026]
  -> singleton routing statistics do not identify coalition-aware function loss

Mueller, causal abstraction/redundancy cautions [R, 2024]
  -> generic intervention semantics and identifiability limits
  -> R2-G01 no-free-lunch reduction absent structural router/function linkage
```

The positive geometric-control branch fixes a special routed geometry; the
negative modularity branch measures released models under explicit ablations.
Together they already exhibit regime dependence.  The unoccupied statement
would need an observable structural variable that predicts coalition-aware
functional substitutability without using the ablation response itself.  The
frozen gap supplies no such variable.

## R2-G02 — exact deletion, retained information and recomputation

```text
Cao--Yang additive SQ summaries [P, IEEE S&P 2015]
  -> exact deletion from nonadaptive additive statistics

Ghazi et al. ticketed schemes [P, COLT 2023]
  -> mergeable Encode/Merge/Decode
  -> central versus distributed auxiliary memory
  -> Cherapanamjeri et al. space complexity [P, COLT 2025]
       -> Eluder/star/hollow-star based lower/upper bounds

Bourtoule et al. SISA [P, IEEE S&P 2021]
  -> checkpoint/slice replay construction
Ullah et al. stochastic trace replay [P, COLT 2021]
  -> exact-in-distribution unlearning with stored execution state
Sekhari et al. minimizer/Hessian summary [P, NeurIPS 2021]
  -> approximate certified deletion under regularity

Acar--Blume--Donham self-adjusting traces [P/R, ESOP/full formal text]
  -> dependency trace + change propagation = from-scratch evaluation
Frandsen--Miltersen--Skyum dynamic word problems [P, 1993]
  -> affine-update deletion as dynamic noncommutative product
Griewank--Walther Revolve [M/P identity]
  -> checkpoint-memory/recomputation schedule

Yu et al. terminal/path-oblivious impossibility [R, 2025]
  -> closes forget-gradient-only interface, not stronger traces
Hu--Schölkopf--Sanyal online deletion [R, 2025]
  -> explicit skip semantics + approximate distributional guarantee
```

The graph separates four non-equivalent axes: central versus distributed memory,
batch versus path-dependent programs, exact parameter/function equality versus
distributional approximation, and storage versus deletion-time/recomputation.
They cannot be flattened into the proposed sequence of trace names.

## R2-G03 — affine products, reshuffling and commutators

```text
Recht--Ré noncommutative AGM program [P, COLT 2012]
  -> Lai--Lim counterexamples [P, ICML 2020]
  -> ordered-product summaries cannot be replaced by scalar exposure generally

HaoChen--Sra quadratic reshuffling [P, ICML 2019]
  -> finite-epoch order effects and rates
Safran--Shamir reshuffling lower bounds [P, COLT 2020]
  -> noncommuting quadratic obstacles
Liu reshuffling dominance [P, COLT 2026]
  -> finite-epoch comparison under explicit assumptions

Lok--Sonthalia--Rebrova exact error dynamics [P, ALT 2025]
  -> noncommutative polynomial/ordered-product risk object
Nguyen--Phan--Kalagnanam [R, 2026]
  -> explicit second-order cancellation analysis
Luo et al. curriculum/LR interaction [P, ICLR 2026]
  -> scalar quality/exposure narrative with optimization dynamics

BCH/Lie-product expansion [standard reduction]
  -> second-order pairwise commutator
  -> higher ordered products/nested commutators
homogeneous-coordinate lifting [standard reduction]
  -> affine bias terms are part of the full affine commutator
```

The exact two-component identity is the full affine commutator.  The exact
three-component difference is an ordered cubic product plus pairwise
commutators; BCH or Magnus expansions re-express rather than create this
mechanism.  Existing reshuffling work supplies the ML-specific finite-epoch
context, leaving no paper-scale residual under the frozen statement.

## Cross-gap conclusion

- G01 fails before theorem comparison because the proposed boundary variable is
  not observable independently of the response and credible evidence is
  released-model intervention work.
- G02's meaningful versions split across already explicit information/access
  models; its unrestricted minimum is the counterfactual quotient.
- G03's finite decisive algebra maps to standard affine ordered products and
  established reshuffling theory.

No edge in this graph is inferred from a search failure.  Routing-only records
are retained in the search log and bibliography only where their identity was
verified; they do not establish exclusion.
