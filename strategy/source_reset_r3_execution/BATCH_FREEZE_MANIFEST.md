# Source Card Batch Freeze Manifest

## Frozen batch

- Batch freeze time: `2026-08-11T16:35:04.7918173+08:00`.
- Batch file: `strategy/source_reset_r3_execution/SOURCE_CARD_BATCH.md`.
- Byte count: `13909`.
- SHA-256: `F6B99BEDE645240CDDCA9B836CBB0FAC6031D2549A4075203458D1D95CAF378D`.
- Complete Source Card count: `1`.
- Frozen Card IDs: `R3C-01`.
- Qualified-lead tombstones: `0`.
- Unfilled Card slots: `2`; their collision templates `C2A`, `C2B`, `C3A`,
  and `C3B` are void and cannot return to discovery.

## Zero gate-observation state

At the recorded batch freeze time, no Card-level `G1`--`G9` judgment had been
made or observed, no collision-reserve formulation had been executed, no
portfolio-versus-null judgment had been made, and no probe design had been
created. Discovery results and qualified-lead evidence were known, as required
to construct the batch; they did not include a Card gate result.

## Immutability

The exact 24-field Card is now frozen. No substantive amendment, refill,
replacement, backup lead, or new Card is permitted. If a gate later reveals a
defect, `R3C-01` is closed at that gate rather than edited. The recorded hash
is the authoritative pre-gate Card hash.
