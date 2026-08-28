# Phase 1R9 Clerical Repair Log

## CR-001 — Per-parent batch-manifest filename aliases

- Time: `2026-08-10T13:08:42.6634470+08:00`.
- Reason: the PI request names `BATCH_FREEZE_MANIFEST.md`; the pre-screen files
  were named `BATCH_MANIFEST.md` even though they contained and performed the
  required frozen batch-manifest function.
- Before: the three requested alias paths were absent; SHA-256 `N/A`. The
  canonical pre-screen manifests existed at hashes
  `09D0FE9B85747CC6B529092F0F2871D48A7C72FE7840ABC49310B91CD2181EB7`,
  `24D7D605CE1FADB9210EB76B534465EC5FFC5542621B0388052AAB1B0F914FA2`,
  and `5D9B326607A758A978835B204376C04504544DE77E34F648BD2FE0D003BD0798`.
- After: three append-only path aliases point to those canonical files and the
  already frozen global manifest. Their hashes are recorded in the execution
  artifact manifest.
- Observation disclosure: Pass-3B results had been observed before this
  clerical path correction.
- Semantic audit: no existing byte, hash, charter, descriptor, inventory,
  budget, gate, screen, selection, result, or scientific meaning changed. The
  aliases cannot be used as a second freeze event or as evidence that the
  correction preceded screening.
