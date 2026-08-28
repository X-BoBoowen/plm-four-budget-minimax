# Frozen Visual and PDF Gates

**Frozen:** `2026-08-23T13:28:07.2017173+08:00`, before candidate compilation or rendering.

The candidate passes only if all conditions hold:

1. Official ICLR 2027 style/BST bytes match the official archive.
2. Compilation reports zero LaTeX errors, undefined citations/references, duplicate labels, and overfull boxes.
3. PDF is US Letter, anonymous, unencrypted, and has no active `\iclrfinalcopy`.
4. Metadata and embedded strings disclose no author identity, username, institution, or absolute filesystem path.
5. All 21 pages are rendered at sufficient resolution and visually inspected.
6. No colored hyperlink frames/backgrounds, clipping, overlap, black blocks, missing glyphs, unreadable mathematics, or table overflow appear.
7. Figure 1 is sharp; the prior-work table is not further shrunk.
8. Page 9/10 boundary matches the page ledger; appendices are complete.
9. Link annotations remain clickable, and every annotation border/color/appearance is programmatically certified invisible rather than accepted from screenshots alone.

Any unresolved item triggers `CANDIDATE BUILD INCOMPLETE — FORMAT, VISUAL, OR ANONYMITY DEFECT REMAINS` unless another fatal terminal applies.
