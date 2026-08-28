# Score and Terminal Rules

Status: `FROZEN BEFORE SCIENTIFIC EVALUATION`.

## Official-source snapshot

Accessed `2026-08-23`:

- `https://iclr.cc/Conferences/2027/ReviewerGuidelines`;
- `https://www.iclr.cc/Conferences/2027/AreaChairGuidelines`;
- `https://iclr.cc/Conferences/2027/AIPolicyForReviewers`;
- `https://openreview.net/group?id=ICLR.cc%2F2027%2FConference`;
- `https://docs.openreview.net/reference/default-forms/default-review-form`.

As of freeze, the public ICLR 2027 Reviewer Guide specifies the qualitative
review duties but does not display a separate numeric dropdown.  The official
public OpenReview default review form supplies the current explicit scale.
This mock freezes that scale rather than importing a prior-year scale from
memory.  A later ICLR form change cannot retroactively alter this round.

## Overall score: 1--10

1. trivial or wrong;
2. strong rejection;
3. clear rejection;
4. okay but not good enough — rejection;
5. marginally below acceptance threshold;
6. marginally above acceptance threshold — weak accept;
7. good paper — accept;
8. top 50% of accepted papers — clear accept;
9. top 15% of accepted papers — strong accept;
10. top 5% of accepted papers — seminal/highlight.

The frozen Terminal-A weak-accept threshold is score `6`.

## Confidence: 1--5

1. educated guess;
2. willing to defend, but central misunderstanding is quite possible;
3. fairly confident;
4. confident but not absolutely certain;
5. absolutely certain and very familiar with the relevant literature.

## Official qualitative requirements

Each report must address claim support/soundness, significance/value to ICLR,
novelty/literature placement, clarity, strengths/weaknesses, questions, and
ethics.  Reviewers should be rigorous, open-minded, concise, and should read
the full paper and relevant work.  Appendix/supplementary material is not
required reading, but may answer questions.  The official AI policy would
require disclosure for actual LM-assisted OpenReview reports; this internal
mock package must not be uploaded as an undisclosed official review.

## Frozen terminals

### Terminal A

`FULL MOCK REVIEW CLEARS ACCEPTANCE BAR — NO REJECT-LEVEL FLAW IDENTIFIED`

Requires simultaneously: no correctness blocker; no direct/routine collision;
at least three of four scores at least 6; Reviewer A at least 6; Reviewer B at
least 6; no unresolved fatal issue; AC at least defensible accept; and no
reject-level main-text-only information gap.  Progress becomes 90%.

### Terminal B

`FULL MOCK REVIEW REQUIRES MAJOR REVISION — CANDIDATE-C0 PRESERVED`

Applies when no theorem/collision fatal exists but one or more repairable
reject-level concerns remain.  Progress stays 85%.

### Terminal C

`FULL MOCK REVIEW FINDS SCIENTIFIC BLOCKER — RETURN TO FORMAL PROGRAM`

Applies to a theorem correctness, quantifier, or direct/routine-collision
blocker.  Progress must be reassessed below 85%.

### Terminal D

`FULL MOCK REVIEW FINDS ICLR-SIGNIFICANCE DEFICIT — REPOSITION OR WITHDRAW`

Applies when mathematics may be correct but the AC finds the contribution or
ML relevance below the ICLR floor.  Progress does not increase.

No averaging rule may override a fatal issue or the explicit Terminal-A
conditions.
