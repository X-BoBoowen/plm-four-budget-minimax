# Frozen source-admission rules

Status: `FROZEN BEFORE ANY R1 NEW SEARCH`.

## Evidence classes

- **P1 admitted:** author/publisher/venue primary full text with identifiable
  version and theorem/algorithm/page locator.
- **P2 admitted with version warning:** older primary full text when a newer
  version exists but cannot be retrieved; no claim may exceed that version.
- **L lead only:** abstract page, search snippet, survey, blog, slide deck,
  secondary citation, citation count, or model memory.
- **X excluded:** unverifiable, inaccessible, ambiguous-title, or source whose
  theorem field cannot be recovered.

Theorem-level overlap, routine implication, and open-problem resolution may be
supported only by P1/P2. DOI/Crossref and venue pages verify bibliographic
fields but do not replace the full theorem text.

## Required source record

`Source ID | Exact version/date | Primary URL/local path | Author/title/year/venue/DOI-or-arXiv | Theorem locator | Model | Access | Quantifiers | Assumptions | Conclusion | Admission | Notes`

## Integrity rules

- Record all executed queries, including zero-result and unfavorable results.
- Do not delete a source because it weakens novelty.
- Search non-hit is never positive novelty evidence.
- Use current/fullest primary version when available and state version drift.
- Quote at most the minimum words needed; analysis is paraphrased.
- Canonical bibliography and manuscript remain read-only.
