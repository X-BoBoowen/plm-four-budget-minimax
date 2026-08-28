> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM Four-Budget Program — Reviewer 3

Emphasis: `ML RELEVANCE, INTERDISCIPLINARY REACH, AND READABILITY`.

## Review setup

The reviewed packet contains a theorem program and literature audit, not a
manuscript or experiments. The assessment therefore concerns whether a clear
ICLR-facing scientific message can be built from the established result.

## Overall assessment

The result is ML-relevant when framed as a statement about how the bias and
statistical capacity of two black-box nuisance learners propagate into a
downstream target. It is much less compelling if framed as an intricate
formula for one semiparametric coefficient. The phenomenon-first story clears
the ICLR floor because it replaces a coarse product heuristic with a sharp
capacity-saturation law and has an estimator-routing consequence.

## Who would be interested, and why

- users and theorists of DML/orthogonal learning who select black-box nuisance
  classes;
- learning theorists interested in approximation--estimation decompositions
  and critical radii;
- causal ML researchers studying when flexible nuisance fitting helps or no
  longer helps a target functional;
- minimax theorists interested in a native class-complexity lower interface.

## Major strengths

1. Four budgets expose a distinction hidden by two total L2 errors.
2. The thresholds `a=t` and `b=s` yield a simple phase transition despite the
   full formula's complexity.
3. Removing O or P gives an `n^(1/8)` error on explicit sequences, so the
   phenomenon is not a constant refinement.
4. The public O/R selection rule turns the characterization into a learner
   design/diagnostic principle when class budgets are declared.
5. The theorem is compute-independent: its validity does not rest on large
   experiments or a particular neural architecture.

## Major concerns

1. The budgets are class indices, not generally observable realized errors.
   The future paper must call its selection consequence oracle/budget-aware.
2. The current result does not adapt across a library of classes or unknown
   budgets. This is a limitation and a credible future direction.
3. If exposition begins with SADE/TAME technicalities, reviewers may see a
   statistics-only incremental result. The capacity law and phase rays must
   lead.
4. A neural-network example could improve accessibility, but it is not needed
   to establish the theory and must not become a second scientific dependency.

## Technical failings that need resolution in a future paper package

- Provide a main-text M1 statement in plain language.
- Give one O ray, one P ray, and one saturation ray before the full regime
  table.
- Separate inherited upper architecture from the new lower/characterization
  contribution in the claim budget.
- State explicitly that budget adaptation and polynomial runtime for arbitrary
  encodings are not proved.

## Assessment against source-grounded criteria

- **Originality:** credible in the matching phase law, bounded by strong TAME
  and anchored-lower antecedents.
- **Scientific importance:** high within causal/semiparametric ML and relevant
  to generic black-box downstream estimation.
- **Interdisciplinary readership:** statistics and ML audiences overlap; the
  saturation mechanism travels better than the PLM notation.
- **Technical soundness:** established by the supplied package under M1.
- **Readability:** promising, but formula-first exposition would be a barrier.

## Recommendation posture

`SUPPORTIVE IF THE PHENOMENON-FIRST STORY CONTROLS AND KNOWN-BUDGET LIMITS ARE EXPLICIT`.

