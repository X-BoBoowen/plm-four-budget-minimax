# Arbitrary-estimator reduction

Fix the constructed `Gamma*`, `P_X*`, budgets, and `n`. Let `delta_Gamma*` be any Borel rule allowed by Q1. Define the ordinary statistic

`delta*(z_1,...,z_N)=delta_Gamma*(z_1,...,z_N)`.

Because `Gamma*`, its complete frequency allocation, and the budgets are deterministic and common to both labels of every component experiment, `delta*` is an arbitrary Borel statistic of the observed sample. The expected-loss testing inequality therefore applies directly to `delta*`; it does not assume that the learner knows only a smaller component class.

For component `i`, let `Pi_i,0` and `Pi_i,1` be the two finite mixtures over its allocated coordinates and signs. If their target separation is `Delta_i`, then for every `delta_Gamma*`,

`max_l E_{Pi_i,l}|delta_Gamma*−theta_i,l| >= Delta_i/4 [1−TV(Pi_i,0,Pi_i,1)]`.

Each mixture is supported on a subfamily of `P(Gamma*)`. Hence

`sup_{P in P_i*} E_P|delta_Gamma*−beta(P)| >= c_i x_i`.

The proof quantifies over all rules after full disclosure of the common dictionary. No mapping from an estimator for `Gamma*` to an estimator for an old smaller `Gamma_i` is needed.

## Information argument

Public class enlargement supplies no label-dependent side channel: the same finite list is given under both labels and every component. Formally, conditional on the deterministic public input, the data law is still `Pi_i,l`; mutual information with the label is determined entirely by that law. Evaluating unused public functions at X is a measurable post-processing of X and is covered by total variation's data-processing inequality.

Thus “the richer pair may help” is already included in the universal quantifier over `delta_Gamma*`; it cannot invalidate the testing lower bound without violating the certified TV calculation.
