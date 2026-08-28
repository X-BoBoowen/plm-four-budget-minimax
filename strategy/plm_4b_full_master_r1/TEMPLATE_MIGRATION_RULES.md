# Official ICLR 2027 Template Migration Rules

Freeze time: `2026-08-14T20:20:53.6568063+08:00`.

Authorized official URL:
`https://media.iclr.cc/Conferences/ICLR2027/iclr-2027-style-files.zip`.

## Retrieval gate

- Retrieve from that URL only; do not substitute a mirror.
- Record request time, final URL, HTTP result, byte size, and SHA-256.
- Inspect the archive before extraction and retain original style filenames.
- If unavailable or invalid, do not claim 2027-template use and select
  Terminal D unless a stronger terminal already controls.

## Migration invariants

- Migrate only the copied `paper/master_r1/` tree.
- Keep anonymity and omit the final-copy switch.
- Preserve unlimited master length and the complete appendix.
- Use no margin, font, spacing, or style hack.
- Do not modify mathematics to satisfy the template.
- Re-audit the official AI-use requirement and include a truthful statement.
- Retain the theoretical reproducibility statement and complete proof links.

## Validation

The migrated PDF must compile with bibliography, have zero LaTeX errors,
undefined citations/references, duplicate labels, clipping, table overflow,
or unreadable figures. Every page must be rendered and inspected. The theorem
and proof equivalence audit must pass independently of visual success.
