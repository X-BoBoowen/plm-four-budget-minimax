> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-UPPER-R1 Review — TAME-Statement Emphasis

## Assessment boundary

This review asks whether R1 uses TAME exactly as the public v1 source permits.
It does not speculate about an unpublished proof or author intent.

## Overall assessment

The O/R substitutions are faithful to equations (3.2)--(3.3) once their
initial-fit events and HCS radii are granted. R1 correctly refuses to use the
consistency-only Corollary 3.2 globally. The remaining problem is that the
source package does not expose the generic proof or numerical oracle-tuning
range claimed in its prose.

## Strengths

- Membership `hat_mu in G_mu` and `hat_pi in G_pi` is tracked explicitly.
- Opposite-side and all-initial error bounds are not conflated.
- R's squared term and both gray tail terms are retained.
- O/R zero ratios and large reference radii are separated by eligibility.

## Reject-level concerns

1. `lambda asy (...)^2` is not an executable interval. The v1 text says the
   explicit dependence appears in a proof that is absent from the package.
2. Algorithm 1 uses exact argmins. R1's approximate minimizers are reasonable
   but are not covered verbatim by the theorem statement.
3. TAME cannot validate the selected D branch. The exact singleton family
   reaches the D candidate before either TAME branch can protect the proof.

## Technical verdict

`STATEMENT-LEVEL O/R REDUCTIONS ARE PLAUSIBLE; PUBLICATION-GRADE SOURCE AUDIT IS INCOMPLETE; GLOBAL R1 CLAIM FAILS INDEPENDENTLY AT D`.

