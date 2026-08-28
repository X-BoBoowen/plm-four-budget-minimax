> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# ICLR relevance and readability review

Artifact reviewed: Candidate-C1 pre-revision PDF, SHA-256
`FAAA324199E14FF338E3C780A824507F5354CE9F16E3E04781B01850CBD61090`.

## Readability and relevance

The manuscript has a clear single message.  Page 1 states the matching law and
the independent directional terms before discussing the boundary.  Pages 1--2
separate public inputs from unavailable information.  Pages 3--6 then explain
the upper selector, the two directional witnesses, the remaining mechanisms,
and lower assembly in the same order in which a reader would test credibility.
Pages 7--9 interpret the result and state nonclaims.

Figure 1 on page 3 and Tables 2--3 on pages 5--6 make the two most important
relationships legible: O/P differ by channel, and each creates an `r^2` versus
`r^3` ray.  Table 4 on page 8 is an effective self-audit.  The main theorem can
be understood without opening the appendix; the appendix is needed to verify
finite-mixture constants and the calibrated upper proof.

The topic fits ICLR because it studies what can be learned from modular
black-box nuisance learners under a native data/interface model, not only a
classical asymptotic efficiency calculation.  The absence of experiments is
appropriate: Figure 1 is an analytic visualization and the result is wholly
theoretical.

## Presentation concerns

- Red hyperlink boxes are visibly distracting on pages 3--5 and 8.  Removing
  link borders would improve polish without changing official dimensions.
- Figure 1 uses small type, though it remains readable at full-page rendering.
- The reader encounters several symbols quickly on page 2; Table 1 and equation
  (4) mitigate this, and further expansion would likely hurt the nine-page
  balance.

## Assessment

- Correctness: 7/10 from the main-text dependency story.
- Novelty: 6/10.
- Significance: 6/10.
- Clarity: 8/10 after minor visual cleanup.
- Assumptions: prominently disclosed.
- Prior-work attribution: clear and appropriately cautious.
- Appendix dependence: acceptable for correctness verification; not required
  to understand the contribution.
- ICLR relevance: 7/10.
- Reject-level flaw: none; visual polish is minor.
- Overall score: **6/10 (weak accept)**.
- Confidence: **4/5**.

## Post-revision re-audit

Final Candidate-C1 PDF SHA-256:
`B380166CEF047FBF01C8ACD15F9549849A7787854C0B3463BCF997264735A177`.
The requested link-border cleanup is visible on pages 3--5 and 8--9.  The
figure remains readable, the main text remains nine pages, and no float or
page break moved.  The final-PDF readability gate passes with the same score.
