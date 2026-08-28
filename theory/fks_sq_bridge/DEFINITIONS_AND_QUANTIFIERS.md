# Definitions and Quantifier Audit

All classes below are finite when used by the hostile falsifier. This avoids measurability distractions; it does not turn an average guarantee into a uniform one.

## Core notation

- `X`: instance domain; `H subset {+1,-1}^X`; `rho in Delta(X)`; target `h in H`.
- `D_{h,rho}`: draw `x~rho` and label `y=h(x)`.
- `L_{01}^{h,rho}(a)=Pr_{x~rho}[sign(a(x)) != h(x)]`.
- `phi:X->R^d`: feature map; coefficients `w` may depend on `(h,rho,phi)` after `phi` is drawn unless a definition says otherwise.

## Dimension notions that must not be interchanged

1. **Standard dimension complexity.** `dc(H)` is the least `d` for which `exists phi:X->R^d forall h in H exists w` with exact sign representation on all `X`.
2. **Confident dimension complexity.** `dc_delta(H)` permits one distribution `P` over maps, fixed before `(rho,h)`, and requires `forall rho forall h, Pr_{phi~P}[inf_w L_{01}^{h,rho}(<w,phi>)=0] >= 1-delta`.
3. **Universal probabilistic dimension complexity.** `dc_epsilon(H)` permits one `P`, fixed before `(rho,h)`, and requires `forall rho forall h, E_{phi~P}[inf_w L_{01}^{h,rho}(<w,phi>)] <= epsilon`.
4. **Average probabilistic dimension complexity.** For a fixed prior `mu`, KM25 defines `adc_{epsilon,delta}(mu)` as the least `d` for which `exists E` such that `Pr_{h~mu}[ forall rho, E_{phi~E} inf_w L_{01}^{h,rho}(<w,phi>) <= epsilon ] >= 1-delta`. The single `E` may depend on `mu`, but not on the realized `h` or on `rho`.
5. **Margin complexity.** An exact sign embedding plus a normalized positive margin. It is neither `dc_epsilon` nor `adc`.

## SQ distinctions

- `sq(H,rho)` is the classical distribution-specific pairwise-correlation dimension; KM25 uses `sq(H)=max_rho sq(H,rho)`.
- A distribution-independent SQ learner must work for every `rho`; an adaptive general SQ query may depend on labels and prior oracle responses.
- CSQ restricts queries to correlational form. FKS OQ2 is about general SQ, so no CSQ result is substituted.
- Weak learning means advantage over `1/2`; strong learning means arbitrarily small error. A weak learner valid separately for every reweighting distribution is not automatically a fixed nonadaptive feature family.
- Feldman's randomized statistical dimension characterizes randomized SQ search complexity through distributions over query covers/solutions. It is not an embedding dimension and does not authorize a query-to-feature quantifier exchange.

## Loss/probability distinctions

- A squared-loss bSGD premise can yield a classification-error premise through an explicit inequality; it does not identify the feature distribution.
- `E_h Pr_r[event] >= p` yields only a lower bound on the mass of targets with nontrivial conditional success. It does not yield `Pr_h[Pr_r[event]>=p] >= 1-delta` for arbitrary `delta`.
- A fixed-`rho` statement does not become a simultaneous `forall rho` statement without a finite cover, compactness/continuity argument, or a genuinely uniform construction.

## Complete quantifier prefixes

### FKS Open Question 2

For every domain `X`, class `H`, and `epsilon<1/4`: if there exists a randomized adaptive general `(m,tau)`-SQ algorithm `A` such that

`forall rho in Delta(X) forall h in H forall valid oracle-answer transcripts, E_{A-randomness}[L_{01}^{h,rho}(A)] <= epsilon`,

does it follow that `dc(H) <= C m/tau^2` for a universal constant `C`?

### Karchmer--Malach main claim (Theorem 3.3)

For the printed parameter regime and any prior `mu`, if

`exists A_bSGD forall h in F forall rho, err_sq(A_bSGD,D_{h,rho}) <= 1/10`,

then `exists d<=poly(Tp/c^2) exists E_mu over phi:X->R^d` such that, for arbitrarily small constant `epsilon,delta>0`,

`Pr_{h~mu}[forall rho, E_{phi~E_mu} inf_w L_{01}^{h,rho}(<w,phi>) <= epsilon] >= 1-delta`.

### Frozen load-bearing proof claim

For every finite `F,X`, prior `mu`, and example distribution `rho`, let `f,g` be independent draws from `mu`, `x,z` independent draws from `rho`, and define the oracle predictor

`P_or(z)=g(z) g(x) f(x)`.

The public proof asserts that `B=g(x)f(x)` may be replaced by a Bernoulli draw having the same marginal mean and sampled independently of `(f,g,z)`, obtaining `P_dec(z)=g(z)B`, without losing the positive weak-prediction guarantee required for Eq. (7). Equivalently, it asserts that the joint dependence of `B` on `(f,g)` is irrelevant to the correlation with `f(z)`.

### Desired minimal repair

Under the same objects and without permitting the feature sampler to depend on the realized target,

`exists Q_{mu,rho} over target-independent functions q:X->{+1,-1}` such that `E_{f~mu,q~Q} [E_{z~rho} q(z)f(z)] >= gamma(sq(F))>0`,

and the same `Q_{mu,rho}` must support the downstream target-mass and shared-feature requirements. Any repair that samples `f(x)` from the realized target changes this prefix and is inadmissible for ADC.

### Hostile falsifier

`exists X={x0}, F={f_+,f_-}, mu=(1/2,1/2), rho=delta_{x0}` such that the oracle predictor has accuracy one, while the independently resampled version prescribed by the frozen claim has accuracy exactly one half. Thus the claimed preservation of any positive weak advantage fails by an exact gap `gamma`.

## Explicit illegal exchanges found

1. `B=g(x)f(x)` is independent of neither the pair `(f,g)` nor the target-feature joint law. Marginal resampling breaks the correlation used in Eq. (6).
2. The conditioned-prior argument changes `mu` to `mu'`; because `Predict_rho` samples `g~mu` and its Bernoulli law is prior-indexed, it also changes the predictor. The bad set was defined using the old predictor.
3. The proof derives a fixed-`rho` statement and then prints `forall rho` inside the event over `f` without a uniformization argument.
4. Appendix A.3 chooses `rho_i` adaptively from the target-specific boosting transcript, whereas ADC requires one `E_mu` fixed before the target and initial `rho`.

