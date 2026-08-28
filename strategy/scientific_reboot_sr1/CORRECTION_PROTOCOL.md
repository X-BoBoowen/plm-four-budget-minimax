# SR-1 Administrative Correction Protocol

**Authorization:**
`AUTHORIZE SR-1 ADMINISTRATIVE CORRECTION AND ONE XOP-001 CENTRAL-MECHANISM KNOCKOUT PROBE`

**Freeze time:** `2026-08-10T15:27:23.8333466+08:00`  
**Pre-correction PROJECT_STATE SHA-256:**
`A8B23B19D3A2A23777EE91687531BDEDE891E04CE18B69490226F14FF447C80C`  
**Pre-correction DECISION_LOG SHA-256:**
`E70657AFA325A0EAE4130BD23A2318E9FD748CBC900C56EC41C190866BA09823`

## Scope

This is a byte-audited administrative correction. It may:

1. archive the current `ADOPTION_CARDS.md` without changing its bytes;
2. reorder each XOP-001--XOP-003 card into the PI-prescribed 20-field schema;
3. copy missing fields mechanically from the frozen source/problem ledgers,
   faithfulness/collision/historical audits, portfolio decision, and red team;
4. replace the plural SR-1 terminal with the exact one-survivor terminal; and
5. append correction provenance to the decision and project-state records.

It may not rerun search, change a candidate, add a scientific judgment, alter a
fatal gate or audit verdict, create scientific credit, revive XOP-002/XOP-003,
or authorize anything beyond the already approved XOP-001-K0 probe.

## Canonical 20-field schema

Every corrected card must contain exactly these numbered fields in this order:

1. External Problem ID;
2. title;
3. primary source complete bibliographic information;
4. primary URL/OpenReview/arXiv/DOI;
5. exact short quotation;
6. exact locus;
7. faithful formal statement;
8. learner/system;
9. native access and unavailable information;
10. assumptions;
11. quantifier order;
12. dimension/asymptotic regime;
13. known theorem/result;
14. exact unresolved residual;
15. later-work collision status;
16. historical-distinction status;
17. why important to ML/ICLR;
18. theoretical understanding changed if resolved;
19. paper-scale theorem-stack plausibility;
20. disposition and maximum risk.

No prose outside these 20 fields may substitute for a missing card field.

## Acceptance checks

- archived hash equals the original canonical hash
  `9ECD14C87801010B01A229EA604CE72141B6722ADAB36A129503A2FF8AB183E1`;
- exactly three cards and exactly 20 numbered fields per card;
- all field labels match the frozen schema in order;
- source quotations and URLs are literal mechanical copies;
- XOP-001 remains zero-credit eligible, XOP-002 remains E6-dead, and XOP-003
  remains E2-dead;
- the corrected portfolio terminal is exactly
  `SR-1 COMPLETE — REQUEST PI REVIEW OF 1 EXTERNALLY SOURCED OPEN PROBLEM`;
- no search, source, faithfulness, collision, historical, or scientific record
  is changed.

Failure of any check terminates as:
`BLOCKED — SR-1 ADMINISTRATIVE CORRECTION FAILED`.

After this protocol freezes, its bytes may not be amended.
