# Phase 1R9 Freeze and Clerical Integrity Audit

## Verdict

`DOCUMENTATION DEFECT — SCIENTIFIC ORDER VALID BUT CLAIM MUST BE QUALIFIED`

The original per-parent batch manifests and the global seal genuinely precede
all three fatal-screen registers, and their recorded hashes match the immutable
descriptor files.  Thus the scientific requirement “freeze before observing
fatal-screen outcomes” was met.  Three later files named
`BATCH_FREEZE_MANIFEST.md` are ordinary explanatory records, not filesystem
aliases to the original manifests.  They must never be described as the
original freeze event or as retroactively satisfying an exact-path
requirement.

## Evidence hierarchy

1. File content and current SHA-256 matched against the frozen execution
   artifact manifest.
2. Original manifests' internal descriptor hashes and the global-seal hash.
3. Filesystem creation/last-write times, used only as corroborating order
   evidence rather than a cryptographic timestamp authority.
4. The clerical log's contemporaneous explanation of the naming defect.
5. Later explanatory files, used only as pointers—not as freeze evidence.

All 58 rows in the Phase 1R9 artifact manifest matched current bytes.  The
protocol, schema, order file, global seal and final artifact-manifest hashes
also matched their authority records.

## Reconstructed order

| Event | Filesystem evidence (Asia/Shanghai local record) | Interpretation |
|---|---:|---|
| Original O02 batch manifest written | 2026-08-10 13:05:09.811 | Pre-screen batch evidence. |
| Original O03 batch manifest written | 2026-08-10 13:05:09.812 | Pre-screen batch evidence. |
| Original O06 batch manifest written | 2026-08-10 13:05:09.813 | Pre-screen batch evidence. |
| Global batch manifest/seal written | 2026-08-10 13:05:36.396 | Commits the three batches before fatal screening. |
| Three fatal-screen registers written | approximately 2026-08-10 13:06:59.65 | Outcomes observed after the seal. |
| Three `BATCH_FREEZE_MANIFEST.md` notes written | approximately 2026-08-10 13:11:09.77 | Post-screen clerical documentation only. |

The global seal is therefore not reconstructed from later knowledge.  The
later notes cannot be used to prove the order; the earlier original manifests
and global seal already do so.

## What the later files are

The three `BATCH_FREEZE_MANIFEST.md` paths are regular files with ordinary
archive attributes.  Their link metadata is empty: they are neither symbolic
links, hard-link evidence, junctions, nor byte-for-byte replacements for the
original `BATCH_MANIFEST.md` files.  Their contents explain or point to the
original evidence.

Accordingly, the safe vocabulary is:

- **original freeze record:** the three pre-screen `BATCH_MANIFEST.md` files;
- **global seal:** the pre-screen global manifest;
- **post-screen explanatory note:** each later
  `BATCH_FREEZE_MANIFEST.md` file.

“Alias” is technically inaccurate unless qualified as a human-facing path
reference rather than a filesystem alias.

## Exact-path defect

The Phase 1R9 request specified per-parent `BATCH_FREEZE_MANIFEST.md` paths.
The frozen execution protocol operationalized a per-parent “batch manifest,”
and the execution created `BATCH_MANIFEST.md` before screening.  The content
fulfilled the semantic freeze barrier, but the exact requested filename was
not present at that time.

The later clerical action was transparent: it recorded time, reason, the
absence of semantic change, and did not alter the sealed descriptors or screen
results.  Subsequent artifact hashing also makes the current bytes auditable.
This documentation corrects discoverability but cannot cure the historical
path mismatch retroactively.

## Materiality assessment

The defect is **non-material to scientific ordering** because:

- immutable descriptor hashes were committed in original per-parent manifests;
- the global seal committed those batches before any fatal-screen register;
- all nine screens consumed the committed bytes;
- no descriptor, charter, gate, or result changed during clerical handling.

It is **material to record wording** because a claim that the exact named
freeze paths existed pre-screen would be false.  Future summaries must preserve
the distinction above.

## Reviewer-2 challenge and answer

**Challenge:** Later files with the requested name look like backfilled proof;
without a version-control commit, the freeze claim is unverifiable.

**Answer:** The later notes are explicitly excluded from the proof.  The proof
rests on the original manifests' descriptor hashes, the global seal, matching
current bytes, and corroborating file-order evidence.  That establishes the
scientific order to the level supported by this local project record, while the
audit openly declines to claim an external trusted timestamp or exact-path
compliance.

## Final integrity disposition

No authority/hash mismatch and no evidence of semantic mutation were found.
The Phase 1R9 closure remains valid.  The only correction required is precise
historical wording; no scientific artifact is reopened.
