# PMOE-C0 Search Log

## Frozen execution boundary

- New-success budget: `10` independent primary full texts.
- Successful new full texts: `7`.
- Maximum endpoints per work: `3`; observed maximum: `2`.
- Failed-endpoint cap: `20`; observed failures: `7`.
- The mandatory Chowdhury et al. source reread is reported separately and does
  not consume the new-work budget.
- Search non-hit and endpoint failure carry no scientific or novelty meaning.

## Query semantics executed

The frozen meanings were executed using distinct formulations covering:

1. `"proper routing" assumption mixture of experts theorem`;
2. `"discriminative patch" routing mixture of experts`;
3. `"mixture of experts" specialization dynamics theorem router`;
4. `"joint" router expert SGD convergence mixture of experts`;
5. `"top-k" gating convergence theorem mixture experts router`;
6. `"expert assignment" recovery mixture of experts theorem`;
7. `"task-aware routing" theory mixture experts`;
8. `"mixture-of-experts" "feature learning" theorem`;
9. `"router collapse" recovery theorem mixture of experts`;
10. `"provable" expert specialization mixture-of-experts gradient`;
11. `"Patch-level Routing" citations joint training theorem`; and
12. a venue-targeted PMLR search for MoE router gradient dynamics in 2025.

These queries exposed primary candidates; theorem claims were taken only from
successfully read full texts.

## Successful new primary full texts

| ID | Work | Primary full-text route | Bytes | SHA-256 |
|---|---|---|---:|---|
| S01 | Chen et al. (NeurIPS 2022) | NeurIPS proceedings PDF | 1,889,470 | `A7685C04953993DDB4DA7E0EB6201F3C5B2F8D0472E809C949F6492C403B9ABF` |
| S02 | Dikkala et al. (EMNLP 2023) | ACL Anthology PDF | 900,871 | `3CF82D6EA8D994D508C7AC224751403CE9752F3F59DC15A2C06DFB0C258AD289` |
| S03 | Kawata et al. (ICML 2025) | PMLR/GitHub proceedings PDF | 2,004,480 | `F3D0BB31C42B8BCC0B7E5EAFC360910CEAEA012A7F375B2BFCCA951D90152CB2` |
| S04 | Liao and Kyrillidis (2025) | arXiv PDF | 1,482,080 | `02C9E9B4611AF051242585C03997B1D7CD4D23A8E8448F34E0AC2A30F696BF53` |
| S05 | Ahrac et al. (2026) | arXiv PDF | 4,758,200 | `792836FDDE6409AC4280AB9276B2EFD794369E3621864FB4AA309AB580FF69C8` |
| S06 | Li et al. (2025) | arXiv PDF | 1,515,762 | `13055D0ACDDD8DDCB07168D2EE870626B90F2F685C330B0E293C644909C5DE34` |
| S07 | Wang et al. (ICLR 2026) | arXiv v2 PDF | 15,014,832 | `1BC723184B07ABF47C4E4C898C7C366B3432F10C137ED0AB1999DB8E167E3A71` |

The mandatory Chowdhury et al. primary PDF was also reread: 2,559,271 bytes,
SHA-256 `923B291A56D6412634EE9548FA2EA4A265AD6212F88AAB7483CDE7A5BAABB5F3`.

## Failed endpoints

| ID | Endpoint or preserved identifier | Outcome | Scientific meaning |
|---|---|---|---|
| F01 | OpenReview PDF route, candidate identifier beginning `426ce...` | browser-verification page | none |
| F02 | OpenReview PDF route `pwO8jqqra6` | browser-verification page | none |
| F03 | OpenReview PDF route, candidate identifier beginning `771b...` | browser-verification page | none |
| F04 | OpenReview forum route for the Mixture-of-Transformers candidate | HTTP 429 | none; arXiv full text later succeeded |
| F05 | `https://openreview.net/pdf?id=aoorNQFpM6` | browser-verification page | none; arXiv VER full text later succeeded |
| F06 | browser open of `https://api2.openreview.net/notes?forum=aoorNQFpM6` | safe-open rejection | none |
| F07 | direct official OpenReview API request for forum `aoorNQFpM6` | HTTP 403 | none |

The first and third identifiers are recorded exactly to the precision returned
by the discovery result; no full identifier is invented. All corresponding
scientific decisions use alternative successful primary full texts or omit
the inaccessible lead.

## Stop record

The audit stopped at seven new successes because the source-support and
multiple-bridge defects were already decisive and the frozen collision
families were represented. The cap was not treated as a quota.

