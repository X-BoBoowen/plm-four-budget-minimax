# PLANARSEL-K0 primary-source ledger

Cutoff: `2026-08-12T23:59:59+08:00`.  Both governing sources and eleven
additional primary full texts were obtained and inspected.  This is within the
frozen budget of at most fifteen additional texts.  Search misses carry no
novelty credit.

## Governing sources

| ID | Primary source and locator | Full-text evidence | Theorem-level use |
|---|---|---|---|
| PS-01 | Steve Hanneke, Shay Moran, Alexander Shlimovich, Amir Yehudayoff, **Data Selection for ERMs**, COLT 2025, PMLR 291:2634--2665; [PMLR](https://proceedings.mlr.press/v291/hanneke25a.html), [arXiv:2504.14572](https://arxiv.org/abs/2504.14572) | `tmp/pdfs/planarsel/hanneke25a.pdf`; SHA-256 `A39ACC9C51012114A26DA942FC2A5D074EB1748BEB463A69269E14D89B96A67D`; 32 pages including appendices and proofs | Defines sequence-from-support selection with repetition, proves the squared-loss decomposition, exact `d=1`, general lower `2n/(2n-1)`, upper `(n+1)/n`, high-dimensional limit, and the convex-function Caratheodory support reduction used here. |
| PS-02 | Steve Hanneke, Shay Moran, Alexander Shlimovich, Amir Yehudayoff, **Open Problem: Data Selection for Regression Tasks**, COLT 2025 Open Problems, PMLR 291:6225--6229; [PMLR](https://proceedings.mlr.press/v291/hanneke25e.html) | `tmp/pdfs/planarsel/hanneke25e.pdf`; SHA-256 `89830A72359785F2D714B51028BE11ED6E0B13BE4267AA65DC2B75B03B0E553A`; 5 pages | Records `F(2,2)=4/3` and asks for fixed-dimensional sharp values. |

## Additional primary full texts

| ID | Primary source and locator | Full-text evidence | Collision field and verdict |
|---|---|---|---|
| PS-03 | Raphael Tinarrage, **Sharp approximate Caratheodory theorem and application to iterated Delaunay refinement**, 2026, [arXiv:2606.25854](https://arxiv.org/abs/2606.25854) | `tinarrage2026.pdf`; SHA-256 `29D52CAED4185B04BD69252330D2089DD8ADE5BA03C0A6C4DBB930DEC0545606`; 61 pages | Closest forward result.  It gives a sharp *outer-radius-normalized* simplex covering radius for denominator-`k` barycenters.  It does not divide by the target distribution's variance, quantify over arbitrary masses in that normalization, or state `F(2,3)=6/5`.  No direct collision, but strong adjacent lineage. |
| PS-04 | Vahab Mirrokni, Renato Paes Leme, Adrian Vladu, Sam Chiu-wai Wong, **Tight Bounds for Approximate Caratheodory and Beyond**, ICML 2017, PMLR 70:2440--2448; [PMLR](https://proceedings.mlr.press/v70/mirrokni17a.html) | `mirrokni2017.pdf`; SHA-256 `7C613132C5A4588D7AA067C7C0C71CAD0050285CE9FF56A05EC07A901B110BB7`; 9 pages | Dimension-free approximate Caratheodory bounds via mirror descent, measured by ambient norm radius/diameter.  Sparse convex combinations need not have equal weights; no variance-relative planar sharp cell. |
| PS-05 | Victor Reis, Thomas Rothvoss, **Approximate Caratheodory Bounds via Discrepancy Theory**, 2022, [arXiv:2207.03614](https://arxiv.org/abs/2207.03614) | `reis_rothvoss2022.pdf`; SHA-256 `942283CCD6BBD6497D7CF5DD417B831A6CF044DC9EB7664907AA56CB6C6D1EB2`; 16 pages | Discrepancy/radius bounds for convex-body approximation.  Different normalization and no exact fixed `(d,n)=(2,3)` theorem. |
| PS-06 | Dion Gijswijt, Guus Regts, **Polyhedra with the Integer Caratheodory Property**, JCTB 102(1):62--70, 2012, [DOI](https://doi.org/10.1016/j.jctb.2011.04.004) | `gijswijt_regts2012.pdf`; SHA-256 `F081396A6A6CF5CCCE1874D1654B3363AF2C67541DCA34FCF61647D6E2498B55`; 12-page author PDF | Exact integer decompositions for special integral/TU/(poly)matroid polyhedra.  PLANARSEL permits arbitrary real support and optimizes metric error rather than exact lattice decomposition. |
| PS-07 | Alaa Maalouf, Ibrahim Jubran, Dan Feldman, **Fast and Accurate Least-Mean-Squares Solvers**, NeurIPS 2019; [primary proceedings](https://proceedings.neurips.cc/paper/2019/hash/475fbefa9ebfba9233364533aafd02a3-Abstract.html) | `maalouf2019.pdf`; SHA-256 `6902C0A57F492ED25A4AC4067FBC0F49DF8C640AD926FE3730B3EAC9F59B9A3D`; 12 pages | Fast *weighted* exact Caratheodory coresets and covariance preservation.  The selected mean in PLANARSEL is unweighted with denominator fixed to three. |
| PS-08 | Julien Chevallier, **Uniform decomposition of probability measures: quantization, clustering and rate of convergence**, Journal of Applied Probability 55(4):1037--1045, 2018, [DOI](https://doi.org/10.1017/jpr.2018.69), [arXiv:1801.02871](https://arxiv.org/abs/1801.02871) | `chevallier2018.pdf`; SHA-256 `D7A9559216AE6964C251DA09E501BA30076CC3DA0F96B1D27A5DF22C6DFAE00E`; 6-page preprint | Equal-weight empirical quantization with freely located atoms and Wasserstein/global distribution error; selected nodes need not belong to the original support. |
| PS-09 | Ron Peled, **Simple Universal Bounds for Chebyshev-Type Quadratures**, Journal of Approximation Theory 162(12):2317--2348, 2010, [DOI](https://doi.org/10.1016/j.jat.2010.08.002), [arXiv:0903.4625](https://arxiv.org/abs/0903.4625) | `peled2011.pdf`; SHA-256 `93F9972BD332CB8E64F9670FD908C6D2096215CC825931D668152DF9D8FE3DF6`; 33 pages | Equal-weight nodes match several moments, but nodes may be newly chosen in the support interval/domain; it asks existence for sufficiently large node counts, not the best mean error using original atoms at fixed `n=3`. |
| PS-10 | Guillaume Chauvet, Anne Ruiz-Gazen, **A Comparison of Pivotal Sampling and Unequal Probability Sampling with Replacement**, Statistics & Probability Letters 121:1--5, 2017, [DOI](https://doi.org/10.1016/j.spl.2016.09.027) | `chauvet_ruiz_gazen2017.pdf`; SHA-256 `767CCAAB2A576289F558BBF1C57C2F6EB2FCC978CD1F30EBFF91F1C15216A538`; 13-page author version | Pivotal sampling gives variance domination for unbiased totals under prescribed inclusion probabilities.  PLANARSEL's four-point proof distribution is generally biased as an estimator of the mass vector and only its error second moment is controlled. |
| PS-11 | Cyrille W. Combettes, Sebastian Pokutta, **Revisiting the Approximate Caratheodory Problem via the Frank-Wolfe Algorithm**, Mathematical Programming 197:191--214, 2023, [DOI](https://doi.org/10.1007/s10107-021-01735-x), [arXiv:1911.04415](https://arxiv.org/abs/1911.04415) | `combettes_pokutta2023.pdf`; SHA-256 `B63F56C8A06907C36FC43DAD2ED3742635EA88F817BE65CB3151909789EEDB0E`; 21 pages | Sparse convex combinations and algorithmic cardinality bounds; weights are optimized and errors scale with diameter/interiority, not target variance. |
| PS-12 | Timm Oertel, Joseph Paat, Robert Weismantel, **A colorful Steinitz Lemma with application to block-structured integer programs**, Mathematical Programming 204(1--2):677--702, 2024, [DOI](https://doi.org/10.1007/s10107-023-01971-3), [arXiv:2201.05874](https://arxiv.org/abs/2201.05874) | `colorful_steinitz2022.pdf`; SHA-256 `ED3D877E3E262428D3E928F703BBABFE066507D54149497E38B2F66FA5BB712B`; 25-page preprint under the earlier plural-title variant | Steinitz/vector-balancing controls reordered partial sums of zero-sum vectors.  It neither fixes the denominator-three support grid nor supplies the variance-relative constant `1/5`. |
| PS-13 | Dina Barak-Pelleg, Daniel Berend, **Power and Limits of Subset Selection in Statistical Estimation**, 2026, [arXiv:2607.03391](https://arxiv.org/abs/2607.03391) | `barak_pelleg_berend2026.pdf`; SHA-256 `A22D9FB6533E1F2B922CB5E0F1C68351AE7EEDDC74C6C8EE7044353AAFAF7C3E`; 15 pages | Post-2025 forward subset-selection work.  It studies high-probability best subsets inside an i.i.d. sample, requires local density/known target, forbids repetition, and derives asymptotic rates.  It is not the deterministic finite-population worst-case ratio. |

## Search and status conclusion

The theorem-level queries combined the exact source title/object with two
formulation synonym groups: `(equal-weight empirical measure, repeated
barycenter, simplex grid, approximate Caratheodory)` and `(data selection,
unweighted mean coreset, super-teaching, Chebyshev quadrature)`.  Searches
also followed the governing papers forward from `2025-08-12` through the
cutoff and checked neighboring discrepancy, integer-decomposition,
quantization, sampling-design, and quadrature communities.

No inspected theorem directly states or immediately reparameterizes to the
variance-normalized deterministic identity `F(2,3)=6/5`.  This is a
**no-direct-collision finding, not a novelty claim**.  The closest current
result is PS-03; its outer-radius normalization cannot be replaced by the
target variance without an additional inequality that is false uniformly
near highly unbalanced masses.  Conversely, PLANARSEL does not subsume
PS-03's all-dimensional sharp outer-radius theorem.

## Bibliographic field verification

Crossref DOI records were compared against the primary PDFs/proceedings and
publisher pages before writing BibTeX.

- `VERIFIED`: Gijswijt--Regts; Chevallier; Peled; Chauvet--Ruiz-Gazen
  (author PDF supplies the second author omitted by one Crossref rendering);
  Maalouf--Jubran--Feldman; both Hanneke et al. PMLR records; Tinarrage,
  Mirrokni et al., Reis--Rothvoss, and Barak-Pelleg--Berend arXiv records.
- `WARNING RESOLVED`: Combettes--Pokutta has DOI registration/online year
  2021 but final volume year 2023; the BibTeX uses the volume year.  Oertel--
  Paat--Weismantel has DOI/online year 2023, final volume year 2024, and an
  earlier preprint title variant; the BibTeX uses the final journal fields.
- `CRITICAL FIX APPLIED`: Chevallier's final journal title says
  **clustering**, not **classification**; the journal title and pages
  `1037--1045` control.
