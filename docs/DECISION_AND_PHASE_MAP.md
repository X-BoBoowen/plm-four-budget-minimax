# Decision and phase map

## Authority order for a public reader

Use the following order when two records appear to disagree:

1. [CONTROLLING_ARTIFACTS.tsv](../manifests/CONTROLLING_ARTIFACTS.tsv) identifies the current manuscripts and hashes.
2. [Master-R13](../paper/master_r13/main.pdf) controls the scientific statement; its [claim ledger](../paper/master_r13/MANUSCRIPT_CLAIM_LEDGER.md) and [proof index](../paper/master_r13/PROOF_LOCATION_INDEX.md) provide scope/location maps.
3. [PUBLICATION_STATUS.md](../PUBLICATION_STATUS.md) states the current public progress and submission boundary.
4. The historical R10/C8 bounded-revision [protocol](../strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md), [claim rules](../strategy/plm_4b_c7_final_bounded_revision_r0/CLAIM_BOUNDARY_RULES.md), and [audits](../audit/plm_4b_c7_final_bounded_revision_r0/) explain the scientific lineage; the current R13/C11 bindings are recorded in [SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json).
5. Earlier phase decisions, root ledgers, manuscript versions, tests, and reviews are historical or supporting records. They do not override later authority by themselves.

The root [CLAIM_LEDGER.md](../CLAIM_LEDGER.md) intentionally retains superseded percentages, Candidate numbers, and terminals. Its older headings are not current status.

## Artifact roles

| Artifact pattern | Role | What it cannot do alone |
|---|---|---|
| `PROTOCOL.md`, `*_RULES.md`, frozen manifests | Define scope, inputs, gates, allowed changes, and terminals before execution | prove that execution passed |
| `FINAL_DECISION.md` | Record the phase disposition, terminal, credit, and next authorized action | silently broaden the theorem or rewrite prior history |
| `RESULT.md`, theorem/proof files | State mathematical constructions, lemmas, bounds, and proof audits | establish literature novelty or human review |
| audit reports | Record source, build, visual, proof-replay, package, or mutation checks | replace analytic proof or create scientific priority |
| validation tests and outputs | Check identities, boundary cases, regressions, and hostile mutations | prove an analytic theorem from finite test coverage |
| review reports | Supply adversarial objections and reviewer-style evidence | count as independent human peer review when AI-assisted |
| claim/assumption/citation/proof ledgers | Map assertions to locations, restrictions, and dependencies | override the controlling manuscript without an explicit later decision |
| manuscript trees | Preserve technical and anonymous-conference generations | authorize submission or public linking from an anonymous Candidate |

## Phase semantics

The archive uses several recurring states:

- **Open/active:** an authorized obligation or bounded question is being pursued.
- **Closed:** the authorized phase reached a terminal; closure says nothing beyond that phase's frozen scope.
- **Killed:** a direction failed a preregistered scientific or admission gate and receives no continuation by sunk-cost logic.
- **Failed at generation:** no eligible idea or object was produced; this is not evidence that the surrounding domain is empty.
- **Parked/demoted:** work is retained without active allocation. A park is not a hidden success and not a global falsity result.
- **Superseded:** a later artifact controls, while the earlier bytes remain historical evidence.
- **Zero-credit asset:** a package, AI return, test, or review may be useful evidence while receiving zero proof-completion, human-review, novelty, acceptance, submission, or release credit.

Concrete negative examples are preserved in [IDEA_RANKING.md](../ideas/IDEA_RANKING.md), [KILLED_IDEAS.md](../ideas/KILLED_IDEAS.md), and [LESSONS_FROM_G07.md](../LESSONS_FROM_G07.md). The final AI-review boundary is explicit in [RETURN_INTAKE.md](../strategy/plm_4b_c7_final_bounded_revision_r0/RETURN_INTAKE.md).

## How to trace one claim

For a scientific claim:

1. find its exact statement in [Master-R13 source](../paper/master_r13/main.tex) or PDF;
2. check the [manuscript claim ledger](../paper/master_r13/MANUSCRIPT_CLAIM_LEDGER.md);
3. follow the [proof location index](../paper/master_r13/PROOF_LOCATION_INDEX.md);
4. inspect the relevant public appendix source or the PDF when a source is excluded;
5. read the current proof/audit record for known repairs and limitations;
6. treat tests and AI reviews as supporting, not controlling, evidence.

For an archive-accounting claim, start with the public, exclusion, third-party, checksum, and controlling-artifact files under [`manifests/`](../manifests/).

## Excluded state records

The source classification included large root decision/state ledgers whose public paths are excluded as sensitive; their hashes, byte counts, and exclusion classes remain in [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv). Public phase decisions and current status documents provide safe navigation without exposing those closed payloads.

Opaque sensitive rows should remain opaque. Do not try to reconstruct private paths, identities, packages, or contacts from hashes and neighboring records.

## No retroactive history edits

Historical terminals, failures, parks, percentages, and Candidate generations remain as recorded. A new public snapshot may append a successor and update the public guide, but it must not rewrite an older phase to make the path appear linear or uniformly successful. See [PUBLIC_RELEASE_POLICY.md](PUBLIC_RELEASE_POLICY.md).

Master-R12/Candidate-C10 are the immediate historical parent of the controlling Master-R13/Candidate-C11 pair; Master-R11/Candidate-C9 and Master-R10/Candidate-C8 remain earlier lineage. The successor keeps formal progress at 92%, and 95% is not adopted. Author review and responsibility are recorded, but no independent external-human peer review or audit is claimed.
