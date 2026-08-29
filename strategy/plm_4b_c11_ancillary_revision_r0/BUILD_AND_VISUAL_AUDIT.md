# Build and visual audit

## Build

Master-R13 and Candidate-C11 were rebuilt independently with Tectonic 0.17.0 and the frozen font configuration. Both builds exited successfully and produced byte-identical PDFs:

- SHA-256: `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`;
- bytes: `375809`;
- pages: `43`;
- medium: US Letter;
- compilation errors: `0`;
- undefined citations/references: `0`;
- duplicate labels: `0`;
- overfull boxes: `0`;
- underfull horizontal boxes: `0`;
- underfull vertical boxes: `1` per build, the same page-9 flush-bottom diagnostic in both trees;
- other unresolved LaTeX/package warnings: `0`.

The page-count increase from 42 to 43 follows the added centralized compatibility definition and q certificate; no scientific content was deleted or compressed by a layout override.

## Page-limit boundary

PASS. The complete Conclusion is wholly on page 9. Page 10 begins exactly with the non-counted Reproducibility Statement heading, followed by the AI Use Statement and references. No substantive main-text sentence continues onto page 10. The single vertical underfull diagnostic has no visible clipping, excess gap, overlap, or displaced content.

## Full visual inspection

All 43 pages were independently rendered. The Master and Candidate page images agree `43/43`. Five contact sheets and full-resolution key pages, including pages 1, 4--23, 24--43, and especially 9--12, 23, and 39--43, were inspected.

No clipping, overlap, black or blank corruption, broken glyph, displaced table/figure, or page-edge collision was found. Page 43 is sparse but nonblank and valid. The title page says `Anonymous Authors` and double-blind review. Metadata contains no Author, Title, Subject, or Keywords; content and metadata scans contain no local path, username, account, project identity, or email. Link actions are internal destinations or HTTPS URLs only.
