# F3 validation

CPU-only rational validation for diagonal invariance, transverse products,
characteristic polynomials, and Sturm root counts.  Five initial tests were
written before implementation and failed because `code/probe.py` did not
exist.  A sixth exact-spectral test was then written and observed failing before
the characteristic-polynomial/Sturm implementation was added.

Final status: 6 tests passed.  Exact fractions and Sturm counts are
authoritative.  Floating-point eigenvalues are diagnostic only.

