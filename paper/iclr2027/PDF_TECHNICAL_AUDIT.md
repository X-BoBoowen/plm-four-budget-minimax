# Candidate-C0 PDF Technical Audit

Audit date: `2026-08-23`.

## Build

- Engine: Tectonic `0.16.9`.
- Template: official ICLR 2027 style, SHA-256
  `797DEEF41724E93761426AC0CBCCA46279A91CC650DD1F0CE76A4F08D2098EA6`.
- Bibliography style: official ICLR 2027 BST, SHA-256
  `2D67552DB7ED38CCFCCB5957B52F95656E25C249724761D3CF5F7922AD1844C5`.
- Build exit code: `0`.
- Output: 21 pages, 224,407 bytes.
- Output SHA-256:
  `CB05F630FA87FDC57DE31DE886AECB4D5C1A9EAF0A797D300C2608A374C5367D`.
- Encryption: none.

## TeX log gates

| Gate | Result |
|---|---:|
| LaTeX errors | 0 |
| undefined control sequences | 0 |
| undefined citations | 0 |
| undefined references | 0 |
| duplicate/multiply-defined labels | 0 |
| overfull horizontal or vertical boxes | 0 |

The final log contains 12 underfull horizontal warnings and one underfull
vertical warning.  They are inherited from the narrow prior-work table cells,
appendix prose, and a page-height break.  Rendering confirms that none causes
clipping, overlap, or illegibility.

## Geometry and boundary

Every page MediaBox is exactly `612 x 792` PDF points (US Letter).  Numbered
main text ends with the final Conclusion line on page 9.  Page 10 begins the
excluded AI-use and reproducibility statements and then the references.
Appendix A begins after the bibliography on page 11.

## Hyperlink annotation audit

All page annotation dictionaries were parsed, not merely judged from a
screenshot.

- Link annotations: `234`.
- Pages containing links: all 21 pages.
- Links with an action or destination: `234`.
- Links lacking an action/destination: `0`.
- Links with positive `/Border` width: `0`.
- Links with positive `/BS /W`: `0`.
- Visible annotation borders: `0`.

Therefore citation, cross-reference, equation, figure, section, and URL links
remain clickable while their frames are technically invisible.

## PDF verdict

`PASS — OFFICIAL GEOMETRY, COMPLETE RESOLUTION, CLICKABLE INVISIBLE LINKS`.
