# TB-1 Frozen Source Manifest

**Source-object semantic freeze:** `2026-08-10T22:12:18.2694875+08:00`  
**Byte-manifest time:** `2026-08-10T22:14:18.7429046+08:00`  
**Observation state at source-object freeze:** permitted acquisition and the
three mechanical collision batches had completed; no fatal-gate judgment,
portfolio score, Reviewer-2 disposition, or final selection had been written
or observed.  
**Status:** `FROZEN — THREE OBJECTS — NO REPLACEMENT`

## File and extraction hashes

| Artifact | SHA-256 |
|---|---|
| `ideas/tb1/SOURCE_OBJECTS.md` | `7AF2D5E5CBC5B2749E16E9E46C9D2568D8B63786B15641AD0F069D008E4D0675` |
| `literature/tb1/THEOREM_EXTRACTIONS.md` | `648B141D8A5B07E6131ACF41E68FD1EAF7022BC8C37FDAB588F0440C29C91DC2` |

## Byte-level object entries

Each card hash is SHA-256 of its exact UTF-8 substring beginning with its
`## TB1-S0x` heading and ending immediately before the next object heading (or,
for `S03`, before `## Simultaneous-freeze integrity`). Separator material is
included where it lies inside that interval. This method is fixed here and is
not used to edit the source-object file.

| ID | UTF-8 bytes | SHA-256 | Freeze label |
|---|---:|---|---|
| `TB1-S01` | 6326 | `37E1134D68532082BB38F2A7BA867F0ADA242F6BB41FA834534CF8824B588AD7` | `FROZEN SOURCE OBJECT — NOT THEOREM / NOT IDEA / NOT NOVELTY CREDIT` |
| `TB1-S02` | 6260 | `77CC2E256D6A42D24E3BDBF0F817FA374CE370B597F0F027943AD56F834FF14C` | same |
| `TB1-S03` | 5925 | `A344DF2670DB5DED9C228CC76CF05D5EA8A4F61FAAAE93C4FAD90E8F1F321B8C` | same |

## Lock semantics

- Object count is `3`; this is a cap hit, not a survival quota.
- All twelve scientific fields and administrative bibliographic identities
  were present before this manifest.
- Raw search-engine rank uncertainty was disclosed inside each card and was
  not reconstructed. Primary theorem identity is independently verified.
- From this manifest onward no object can be created, replaced, repaired,
  split, merged, or transferred.
- A fatal object keeps its ID and receives zero credit.
- Fatal screens may cite frozen language but may not amend it.
- Amendment status: none. A byte-rendering correction, if ever necessary,
  must be appended, timestamped, semantics-preserving, and cannot change a
  gate outcome.
