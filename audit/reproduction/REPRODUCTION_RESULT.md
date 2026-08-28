# H0 reproduction result

Run time: `2026-08-24T03:04:22+08:00`  
Run directory: `runs/20260824-030422/`

## Result

- Every named Proof-Complete-R1 governance input, proof-obligation matrix, final decision, Candidate-C1-R1 and Master-R3 main source/PDF, canonical bibliography, and registered K3-R1/K5--K11 proof asset matched its protected SHA-256.
- Candidate-C1-R1 contained 40 files and Master-R3 contained 29 files; no protected file had a modification time after the H0 freeze.
- The explicit H0-normalized source-tree bundle checks passed: Candidate `056DB91A2ED2D72A853AC65E92C4FB6A29FF615EB121F08FBF404F59573EE213`; Master `C49DFC5C81D08F683FA8BB5EEAAC9A85DD758E3DF509F8B18DBAF0ACB55EEF61`.
- Exact test suites passed: P `7`, O `9`, `ab` identities `11`, `ab` falsifiers `5`, M identities `12`, M falsifiers `7`. The source-mutation gate exposed exactly the five registered R0 defects and reported zero defects in Candidate-C1-R1 and Master-R3.
- Copies of Candidate-C1-R1 and Master-R3 compiled successfully. Each rebuilt PDF had 28 US-Letter pages. Each page was rendered to PNG.
- All 28 pages were visually inspected through contact sheets, with formula-critical pages 11, 14, 15, 22, 23, 25, and 28 additionally inspected at full resolution. No clipping, blank page, missing glyph, or broken layout was identified.
- Candidate and Master page-render hashes were pairwise identical. Rebuilt-PDF binary hashes were not required to match protected PDFs because generation metadata may differ.

## Transparent tooling incident

The earlier run `runs/20260824-025903/` stopped before tests and compilation because a newly written helper compared historical R1 directory anchors against a different serialization. Every named protected hash matched, no protected file was written, and the transcript was retained. The corrected helper labels its per-file serializer explicitly as H0-normalized and separately preserves the historical R1 bundle anchors as immutable recorded authorities.

## Interpretation boundary

These checks support reproducibility, byte identity, finite arithmetic, registered-mutation detection, and layout integrity. They do not prove universal mathematical statements, establish novelty, or constitute independent human verification. H1--H12 and the source-attribution packet still require genuine human review.
