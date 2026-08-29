# Public release policy

## Derived-mirror model

This public archive is a curated derived mirror of a separate authoritative working tree. It is not the authoritative research workspace and should not be edited as if it were one.

The snapshot exporter and policy are public:

- [build_public_snapshot.ps1](../tools/build_public_snapshot.ps1);
- [public_archive_policy.json](../tools/public_archive_policy.json); and
- archive-policy/exporter tests under [`tests/`](../tests/).

The generated scientific payload is bound by [SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json) and authenticated at row level by [PUBLIC_FILE_MANIFEST.tsv](../manifests/PUBLIC_FILE_MANIFEST.tsv), [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv), [THIRD_PARTY_LEDGER.tsv](../manifests/THIRD_PARTY_LEDGER.tsv), and [SHA256SUMS.txt](../manifests/SHA256SUMS.txt). Snapshot schema v2 records the authoritative freeze record's original SHA-256 and byte count. When that record is sensitively excluded, the exporter preserves its exact safe locator and the verifier requires the hash and bytes to bind uniquely to that exact sensitive exclusion row; an opaque placeholder never authenticates the authority record.

## Inclusion rules

The public snapshot may include:

- allowlisted first-party text and code under public research roots;
- controlling and historical milestone PDFs explicitly allowed by policy;
- allowlisted figure PDF/PNG assets;
- byte-identical duplicates only where provenance policy requires both paths; and
- sanitized text derivatives when the transformation is format-safe, deterministic, and disclosed.

Each included payload records source/public hashes, source/public byte counts, publication class, and transformation. A sanitized derivative must contain an explicit public-derivative notice and must not be represented as byte-identical. Every public Markdown record below `review/`, except its directory guide, additionally carries the exact first-screen AI/non-human-credit banner and `AI_REVIEW_NOTICE` provenance.

## Exclusion rules

The mirror excludes, among other classes:

- sensitive paths or content;
- private identifiers, local paths, emails, hostnames, credentials, and contacts;
- third-party full texts, extracted texts, source payloads, and conference templates;
- archives and closed packages;
- build intermediates, renders, contact sheets, caches, and temporary directories;
- unsupported binaries and invalid public text; and
- policy-defined redundant duplicates.

Exclusions remain accounted for without reproducing sensitive content. Sensitive paths may be replaced by opaque ledger locators. Third-party exclusions also enter the third-party ledger.

## Sanitization rules

Sanitization is allowed only when it preserves the procedural or scientific meaning of a text file and can disclose the transformation. Public examples replace machine-specific roots or user-profile paths with stable placeholders and add a derivative notice.

Sanitization must not:

- alter a theorem, proof, formula, result, or contribution boundary;
- guess at structured/binary formats;
- retain a private identifier in prose, metadata, or a ledger;
- turn an excluded source into an unattributed paraphrase; or
- hide that the public bytes differ from source bytes.

When safe sanitization is not possible, exclude the payload and ledger the terminal class.

## Documentation overlay and immutable manifests

The snapshot manifests describe 3,139 scientific payload rows created by the exporter. Public-facing guide, status, rights, and release-policy files added afterward form a documentation overlay. They are intentionally not inserted retroactively into the generated payload manifest.

Do not hand-edit a generated manifest to make it match later documentation. That would erase the distinction between exported payload and public wrapper. Verify both layers through the default history-aware publication gate and the committed checksums appropriate to each layer. The gate checks every commit reachable from the publication `HEAD` in addition to the current index and tracked working-tree views.

## Update procedure

A future update should:

1. begin from a separately authorized authoritative-source state;
2. freeze the inclusion/exclusion/sanitization policy for the run;
3. export to a clean destination and fail closed on unrelated collisions;
4. regenerate all payload, exclusion, third-party, controlling-artifact, and checksum records;
5. verify source immutability and public derivative provenance;
6. rerun archive-policy, privacy, link, status-language, and controlling-hash checks;
7. add or update the public documentation overlay without editing scientific history; and
8. publish a new immutable snapshot commit rather than rewriting an earlier release.

## No retroactive history edits

Old terminals, failed routes, parks, zero-credit assets, and superseded manuscripts remain preserved. Corrections should be appended as new evidence or successor artifacts, not backfilled into historical bytes.

## Anonymous-submission separation

Candidate-C11 is an anonymous manuscript; this public archive is a named record. The Candidate source/PDF must not be edited to link to this repository, public maintainer identity, release page, issue tracker, or another de-anonymizing locator.

Public documentation must remain outside the Candidate tree. A public release does not authorize submission, upload, OpenReview action, arXiv posting, or author disclosure. If an anonymous review process is active, its rules and de-anonymization restrictions control.

## Scientific and review boundaries

The release is a research record, not evidence of submission, peer review, acceptance, novelty, priority, an OpenReview action, an arXiv posting, or submission readiness. AI-assisted review evidence remains labeled as AI evidence. Master-R13/Candidate-C11 control; Master-R12/Candidate-C10 are their immediate parent, while Master-R11/Candidate-C9 and Master-R10/Candidate-C8 remain earlier immutable lineage. Formal progress remains 92%, and 95% is not adopted. Author review and responsibility are recorded, but no independent external-human peer review or audit is claimed. The current formal state and next gate are maintained in [PUBLICATION_STATUS.md](../PUBLICATION_STATUS.md).

Rights are separate from release eligibility: see [LICENSE](../LICENSE), [CONTENT_RIGHTS.md](../CONTENT_RIGHTS.md), and [THIRD_PARTY_NOTICE.md](../THIRD_PARTY_NOTICE.md).
