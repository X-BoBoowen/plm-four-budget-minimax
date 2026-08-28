# Provenance and authentication rules

## Custody of future human returns

For each user-supplied alleged human-audit file, the project may only:

1. Preserve the received original bytes without editing, conversion, normalization, reformatting, or redaction.
2. Compute SHA-256 and byte size.
3. Record receipt time and the user's declared source/channel.
4. Check whether the required identity, competence, independence, first-pass, scope, locator, determination, and authentication fields are present.
5. Record an intake status without paraphrasing the scientific content.
6. Forward any scientific issue to the PI for a separately authorized decision.

The project may not improve prose, resolve ambiguity, fill missing fields, translate, summarize in place of the original, infer identity, validate a signature by assertion, or represent AI output as human evidence.

## Authentication classes

- `PENDING AUTHENTICATION`: a file has been received but provenance or required authentication is incomplete.
- `USER-ATTESTED HUMAN SOURCE`: the user supplies a source declaration and the file contains the required identity/authentication fields; this records provenance, not correctness.
- `VERIFIED EXTERNAL AUTHENTICATION`: an independently checkable signature or equivalent mechanism has been verified in a separately authorized step.
- `REJECTED AS GATE INPUT`: AI/project-generated, internally rewritten, missing required fields, or provenance-inconsistent material.

No authentication class is a mathematical, attribution, or collision verdict.

## Separation and privacy

- Identity records are stored only in the internal intake ledger and original-return custody area of a future authorized phase.
- Human identity data never enters anonymous manuscript, blind handoff, or submission archives.
- M and S originals and ledgers remain access-separated until both first passes are complete or the PI authorizes a different handling rule.
- Hash equality authenticates bytes, not authorship or scientific validity.

