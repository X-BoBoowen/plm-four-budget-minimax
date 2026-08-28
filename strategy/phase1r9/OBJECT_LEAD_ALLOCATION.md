# Phase 1R9 Object Lead Allocation

Status: `FROZEN — NO OBJECT OR PARENT REPLACEMENT`

Freeze basis:

- source ledger SHA-256: `52FC646CA2FDB7F11B70989FA7BF2F61E7CECB2C4DBE285F74168CBCAE59147A`;
- search log SHA-256: `B4BC13D275BE1647498A7DD1787ECED8884FE98398DDEC6D8406F0E17F5A6789`;
- closest-theorem screen SHA-256: `752342DF0EEB5746423EC1637D32FC19C367C25390E0F39D7724C4F43ECB1C8B`;
- selection occurred after those source artifacts were frozen and before any Phase 1R9 Object Card content was written.

## Fixed rule

Apply the frozen round-robin mechanically: take the lowest Source ID in each domain in order `D01, D02, D03, D04`; then take the second-lowest Source ID in the same domain order; stop at six; skip an empty domain; never use a third lead or a replacement.

## Allocation

| Allocation step | Domain | Frozen lead | Object ID | Result |
|---:|---|---|---|---|
| 1 | `R9-D01` | `R9-S01` | `R9-O01` | allocated |
| 2 | `R9-D02` | `R9-S03` | `R9-O02` | allocated |
| 3 | `R9-D03` | `R9-S05` | `R9-O03` | allocated |
| 4 | `R9-D04` | `R9-S07` | `R9-O04` | allocated |
| 5 | `R9-D01` | `R9-S02` | `R9-O05` | allocated; total cap reached after step 6 |
| 6 | `R9-D02` | `R9-S04` | `R9-O06` | allocated; stop |

Unallocated admitted leads:

- `R9-S06` (`R9-D03` second lead);
- `R9-S08` (`R9-D04` second lead).

They remain frozen collision/context evidence. They confer no Object ID and cannot replace a closed or invalid allocated Object.

## Frozen counts

- Allocated Object leads: `6/6`.
- Allocated parents: at most `6`, validity not yet determined.
- Object replacements: `0`.
- Parent replacements: `0`.
- Third-lead substitutions: `0`.

