# Forward-citation and current-work audit

## Governing-paper paths

The arXiv, PMLR, COLT accepted-paper, Google Research and DBLP records were
cross-checked.  The current primary version still has Theorem 1 in dimension
one, Proposition 20's universal interval, and the fixed-dimensional question;
no same-record revision contains the DIMTRANS diagonal family.

Exact-title web searches identified one 2026 paper that explicitly cites the
governing work:

- Yu--Mukherjee--Banerjee--Ritov, *Undersmoothing Black-Box Models for
  Functional Estimation* (2026).  Its inspected citation context concerns
  black-box functional estimation and network complexity.  It contains no
  repeated equal-weight finite-population mean-selection theorem and is not a
  collision.

No theorem-bearing slides, workshop notes or author-posted successor on the
same fixed-dimensional mean-estimation object were located.  Amir
Yehudayoff's current homepage lists the 2025 work but no successor; current
Shay Moran/DBLP and Google Research records likewise list only the governing
entry among same-object titles.  This is coverage evidence, not an absence
theorem.

## 2026 mathematical neighbors

1. **Tinarrage, arXiv:2606.25854.**  Theorem 3 is a sharp all-dimension
   repeated-barycenter theorem and explicitly matches Bomze et al. after a
   scale conversion.  It does not cite Hanneke et al. in the inspected full
   text and uses enclosing-radius normalization.
2. **Barak-Pelleg--Berend, arXiv:2607.03391.**  Theorem 1 gives strong mean
   super-teaching rates for subsets of an i.i.d. sample.  The inspected text
   does not cite Hanneke et al.; it forbids repetition and assumes local
   density near the target.
3. **Tripet--Tille, JASA 2026.**  The inherited full-article audit finds
   inequality-balanced sampling and matrix-rounding applications with
   prescribed inclusion probabilities, not the DIMTRANS loss ratio.  It is
   a current operational neighbor, not counted in the core 22 because the
   local full-text provenance was not re-established in A1.

## Coverage failures

- OpenAlex and Semantic Scholar graph endpoints were rejected by the current
  safe-web interface; a previous project pass received HTTP 429 from those
  services and Crossref.
- Google Scholar's complete citing list is not programmatically available in
  this environment.
- Some publisher citation graphs and one earlier OpenReview attachment were
  intermittently inaccessible; no negative inference uses them.
- Author pages are not guaranteed complete or immediately updated.

**Forward verdict:** `NO IDENTIFIED SAME-OBJECT SUCCESSOR; CITATION GRAPH NOT
EXHAUSTIVE; PRIORITY CLAIM PROHIBITED`.

