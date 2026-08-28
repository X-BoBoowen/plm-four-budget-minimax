# PLM-4B Upper Selector Integration R0 Build and Visual Audit

Completed: `2026-08-27T17:49:26.9865456+08:00`.

## Build controls

- Engine: project-local Tectonic `0.17.0`.
- Engine SHA-256:
  `99FFCFDBF1EBF8BDDA9E791942E3D06AEDB12463FDDC33F07DE6F5211C8BF08D`.
- Template: unchanged `iclr2027_conference.sty`; `main.tex` retains
  `\usepackage{iclr2027_conference,times}`, `Anonymous Authors`, and no
  `\iclrfinalcopy`.
- Both builds completed with exit code zero.

## PDF results

| Property | Master-R9 | Candidate-C7 |
|---|---:|---:|
| Pages | 38 | 38 |
| Bytes | 349,670 | 349,670 |
| SHA-256 | `2704C99AEA3D91FC3EBC8210330CEFB473B6BF8DE3DCCE04FDF7F475519FB741` | `2704C99AEA3D91FC3EBC8210330CEFB473B6BF8DE3DCCE04FDF7F475519FB741` |
| Page size | US Letter, 612 x 792 pt | US Letter, 612 x 792 pt |

Substantive main text ends on page 9; references begin on page 10; front
appendix material begins on page 10 after the references; Appendix B begins on
page 12. Thus the ICLR nine-page main-text boundary is unchanged.

## Log and metadata audit

Each retained `main.log` has zero instances of LaTeX error, emergency stop,
undefined control sequence, undefined reference, undefined citation,
multiply-defined label, overfull/underfull hbox or vbox, LaTeX warning, and
package warning. PDF metadata contains only the generic LaTeX creator,
xdvipdfmx producer, and creation time; there is no author, account, local path,
email, or project-identity field.

## Rendering and visual inspection

All 38 pages of both PDFs were rendered at 120 dpi. Raster hashes match
`38/38`; the PDFs themselves are also byte-identical. Four contact sheets
covering pages 1--10, 11--20, 21--30, and 31--38 were inspected. The newly
expanded Appendix-B pages 12, 14, 18, and 20 were additionally inspected at
original rendered resolution. No clipping, overlap, blank or duplicated page,
broken display, stranded heading, illegible type, malformed table, or displaced
page boundary was found. The sole initial 22.5 pt overfull display was repaired
by an algebraically neutral aligned line break, after which both logs were
clean.

Disposition: `BOTH BUILDS AND ALL-PAGE VISUAL REGRESSION PASS`.

