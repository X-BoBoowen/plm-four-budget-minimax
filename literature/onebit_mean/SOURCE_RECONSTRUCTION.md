# ONEBIT-K0 source reconstruction

## Reconstruction status

- Completed for the authority source, the latest Lau–Scarlett theorem source, the AISTATS precursor, the closest concurrent quantization work, and the public direct-resolution source.
- Direct-resolution gate fired before K0 protocol freeze. The remaining older information-theoretic corpus was audited for input/quantifier fit, but no downstream lower-bound synthesis was started.
- Search cutoff: `2026-08-10T17:50:46.3029974+08:00` (Asia/Shanghai).
- Novelty claim: none.

## 1. Authority source and exact open question

Lau and Scarlett, *Open Problem: Is Interaction Necessary for Order-Optimal 1-bit Mean Estimation?*, COLT 2026/PMLR 336, defines

\[
\mathcal D(k,\lambda,\sigma)
=\{P:|\mathbb E_PX|\le \lambda,\ \mathbb E_P|X-\mathbb E_PX|^k\le \sigma^k\}
\]

and permits general one-bit quantizers. In a non-adaptive protocol every query is selected before any response. The final estimator may use the full transcript, and estimator randomness is allowed. Open Problem 1 asks whether arbitrary fully non-adaptive quantizers attain the adaptive order. The local proceedings PDF is [Lau–Scarlett COLT 2026, pp. 1–6](sources/lau_scarlett2026_colt_open_problem.pdf).

For `k=2`, `sigma=1`, `delta=1/3`, `R=lambda`, and `eta=epsilon`, the target order in the prompt is

\[
\log R+\eta^{-2}\log(1/\eta),
\]

with the usual clipped logarithm convention when ratios are constant.

## 2. What was known in the Lau–Scarlett theorem line

### General-tail v2

Lau and Scarlett, arXiv:2604.07796v2 (22 May 2026), supplies the load-bearing statements:

- Theorem 5: adaptive randomized threshold queries achieve the three finite-moment regimes; at `k=2` the refinement term is `O(sigma^2 epsilon^-2 log(sigma/epsilon) log(1/delta))`, plus logarithmic localization.
- Theorem 9: for arbitrary one-bit protocols, including adaptive protocols, the matching lower bound holds in its stated small-error/high-confidence regime. The `k=2` construction uses geometrically separated rare tails and controls an arbitrary measurable query by its induced Bernoulli probability.
- Theorem 11: a stronger non-adaptive lower bound applies only to interval queries (thresholds included). Its proof counts how many cell-specific pairs an interval can inform. That locality property is false for an arbitrary measurable set, which can select any subset of a finite support.
- Theorem 16 and Section 4.3: deterministic global codewords localize the mean non-adaptively with logarithmic cost.
- Corollary 18: after localization, a second query block refines at the optimal order. The block is generated after the first block, so this is a two-stage rather than fully non-adaptive protocol.

The audited local PDF is [Lau–Scarlett arXiv:2604.07796v2, Theorems 5, 9, 11, 16 and Corollary 18](sources/lau_scarlett2026_general_tails_arxiv_v2.pdf).

### AISTATS precursor

The AISTATS 2026 paper/arXiv:2509.21940v2 establishes the earlier sequential threshold/interval picture. It does not contain the later arbitrary-query one-batch construction and does not resolve the COLT question. The local PDF is [Lau–Scarlett AISTATS 2026](sources/lau_scarlett2026_aistats_arxiv_v2.pdf).

### Concurrent quantization paper

Abdalla and Chen, arXiv:2601.07074v1, studies robust mean estimation under dithered one-bit quantization. Its distributed construction assumes a usable quantization range or rough quantile/location information; its location-free alternative begins with unquantized samples. Hence its native access model does not settle the one-bit-only, location-unknown Lau–Scarlett class. The local PDF is [Abdalla–Chen 2026](sources/abdalla_chen2026_arxiv_v1.pdf).

## 3. Direct public resolution

Miao, *Universal Refinement without Interaction: Order-Optimal 1-Bit Mean Estimation*, arXiv:2607.24358v1 (27 July 2026), postdates the COLT open-problem posting and directly answers it.

The decisive fields are:

1. **Same class.** Section 1.1 uses the identical central-moment class for every fixed `k>1`, with discrete, asymmetric, and unbounded-support distributions allowed.
2. **Same one-bit interface.** Definition 1.1 draws a public seed independently of the data; the seed fixes measurable sets `A_1,...,A_n` before any message; device `t` sends `1{X_t in A_t}`; the decoder may use the full transcript and seed.
3. **Full uniform guarantee.** Theorem 2.1 is uniform over `P in D(k,lambda,sigma)` for every `lambda>=sigma>0`, every `0<delta<1/2`, and `0<epsilon<=c_k sigma`.
4. **Matching order.** At `k=2`, Theorem 2.1 uses
   \[
   O\!\left(\ell(\lambda/\sigma)
   +(\sigma/\epsilon)^2\ell(\sigma/\epsilon)\log(1/\delta)\right).
   \]
   Setting `sigma=1` and `delta=1/3` gives exactly the K0 adaptive benchmark up to constants and clipped logs.
5. **No hidden query adaptation.** Section 3.5 generates localization, base, and correction blocks before acquisition. The decoded center changes decoder weights only. Appendix D writes every encoder as a fixed Borel set, generally a countable union of half-open intervals.
6. **Two independent constructions.** The dyadic route uses safe periodic residues and a telescope; the continuous route uses shifted random grids and Rademacher cell colors. Either establishes the upper bound.
7. **Moment/tail mechanism.** In the `k=2` case the moment-matched scale allocation is uniform across `J=O(ell(sigma/epsilon))` levels; a pointwise crossing sum prevents an extra logarithm.

The full audited source is [Miao arXiv:2607.24358v1, Definition 1.1, Theorem 2.1, Corollary 4.4, and Appendix D](sources/miao2026_universal_refinement_arxiv_v1.pdf).

## 4. Direct-resolution comparison in the normalized regime

| Field | K0 target | Miao v1 |
|---|---|---|
| Distribution class | `D(2,R,1)` | full `D(k,lambda,sigma)`, hence `D(2,R,1)` |
| Samples | independent, one fresh sample per bit | identical |
| Encoder | arbitrary measurable non-adaptive set | fixed Borel set, a permitted subclass |
| Randomness | public/private allowed | public coin; sufficient because it is a legal subclass |
| Decoder | arbitrary | full transcript plus public seed; decoder-side recentering |
| Confidence | `delta=1/3` | every `0<delta<1/2` |
| Accuracy | `eta=epsilon` | `0<epsilon<=c_2`; the asymptotic regime relevant to order separation |
| Sample order | `log R + eta^-2 log(1/eta)` | same order at fixed confidence |

Thus the upper bound applies to every prospective finite rare-tail subfamily. No such subfamily can require an order-wise larger number of non-adaptive arbitrary-query bits.

## 5. Why the interval lower bound does not transfer

On a finite support, an arbitrary measurable set is an arbitrary binary incidence row. An interval row is constrained to a consecutive block in spatial order. Theorem 11 exploits the latter restriction to limit simultaneous information across location cells. Arbitrary periodic/coloring sets violate that restriction and can reuse one query across many cells. Miao's construction realizes this possibility explicitly; it is not a loophole left to heuristic coding.

## 6. Older lower-bound and interaction lineage

The following primary lines were checked for exact input/quantifier fit:

- Kipnis–Duchi (2022): symmetric log-concave/location-family asymptotic efficiency; parametric shape, not the finite-moment nonparametric class.
- Cai–Wei (2024): distributed Gaussian mean with independent protocols and a localization/refinement decomposition; Gaussian model and communication-allocation setting.
- Kumar–Vatedka (2026): location–scale families with unknown variance; asymptotic and parametric.
- Dagan–Feldman (2020): interaction separations for other distributed learning tasks; no scalar finite-moment arbitrary-set lower bound.
- Acharya et al. (2022, 2023): interactive information-constraint and structured/high-dimensional lower bounds; their contraction frameworks do not by themselves impose locality on arbitrary scalar incidence rows.
- Duchi–Rogers (2019): locally private estimation via communication complexity; local privacy is a different channel restriction.
- Braverman et al. (2016): distributed SDPI for structured/parametric estimation; no theorem contradicts the universal public-coin encoder.
- Han–Özgür–Weissman (2018) and Barnes–Han–Özgür (2020): geometric/Fisher-information bounds for distributed parametric estimation; the required regularity/geometry does not yield a super-adaptive scalar finite-moment bound.

These sources explain plausible lower-bound tools but cannot overturn an explicit full-class upper bound in the same native model.

## 7. Post-publication status through the cutoff

Exact-title, arXiv-ID, citing-title, arbitrary-measurable, universal-refinement, and interaction-resolution searches found one direct post-open-problem resolution: Miao v1. No later public correction, rebuttal, revised version, or independent follow-up was found through the cutoff. Because the preprint is recent and not peer reviewed, this is a **public direct resolution found**, not a claim of community-validated finality.

## Reconstruction verdict

`DIRECT RESOLUTION FOUND`

The negative K0 target is precluded by a uniform upper bound on the full class. No hard-family or information-lower-bound kernel was initiated.
