# Implementation plan

1. Preserve the authenticated parents and canonical baseline.
2. Derive R13/C11 mechanically.
3. Apply the smallest line-level edits for the six authorized repairs and mirror them exactly.
4. Pass the targeted validator and conduct an independent hostile wording/definition audit.
5. Run the frozen historical test matrix and clean builds.
6. Render and inspect every page; verify the page-9/page-10 boundary and byte-identical pair.
7. Rehash parents and all protected artifacts.
8. Export to the existing release worktree, run PS7/PS5.1 gates, commit/push without force, and verify a fresh clone.
9. Write the decision log, then write `PROJECT_STATE.md` last; perform only read-only checks afterward.
