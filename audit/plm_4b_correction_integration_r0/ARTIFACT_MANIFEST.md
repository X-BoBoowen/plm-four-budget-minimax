# PLM-4B-CORRECTION-INTEGRATION-R0 artifact manifest

Generated after correction integration, clean builds, page rendering, source
equivalence checks, and the three internal audits. SHA-256 is computed over
each file's exact bytes. `DECISION_LOG.md` and `PROJECT_STATE.md` are excluded
because they are the authorized mutable ledgers written after this manifest.

## Frozen protocol

| Relative path | SHA-256 | Bytes |
|---|---|---:|
| `strategy/plm_4b_correction_integration_r0/R0_PROTOCOL.md` | `074226C40DE9CF2BECF0EC2EBB0D4B209A0E1635200497F9C6B27333BD912481` | 2459 |
| `strategy/plm_4b_correction_integration_r0/CORRECTION_IMPORT_MAP.md` | `2B29C353144DFB9814568A33EC595365AD64FAC2EBAD245A8399EA81F388C56C` | 4885 |
| `strategy/plm_4b_correction_integration_r0/PROTECTED_INPUTS.md` | `F4E0EB5E9DB72009370FF37BBEF0BA5D4FB61C749195D1A9AF12FF9EC2D43713` | 5006 |
| `strategy/plm_4b_correction_integration_r0/MASTER_FIRST_RULES.md` | `9926E57468F0DC24209FEA7D4F1541055406A57B24B1C6B0F76C4257FD4BECD3` | 1121 |
| `strategy/plm_4b_correction_integration_r0/SCIENTIFIC_EQUIVALENCE_GATES.md` | `32DFEF97AA566F5DE8A234F36B7F32CFA21F335160377E39D1347C16B5FEA1C5` | 1362 |
| `strategy/plm_4b_correction_integration_r0/BUILD_AND_VISUAL_GATES.md` | `933842377FD063BC8C106A754D1284628AC7A7CAB85204D9D281B99850CC379D` | 1077 |
| `strategy/plm_4b_correction_integration_r0/TERMINAL_RULES.md` | `8D2ED716864D9C63A7CD63C79FA384345586DB9E039542D450062272845D494F` | 1379 |

Ordered frozen-protocol aggregate: `CC74DA95A6755BD128F527CBDD99A453A9DBE89FF0F92683C1ED77AEC827B88F`.

## Source freeze and proof accounting

| Relative path | SHA-256 | Bytes |
|---|---|---:|
| `strategy/plm_4b_correction_integration_r0/MASTER_R4_SOURCE_FREEZE.md` | `F9380925BD8FA2DADE93703AFFF16FB634977A3A02417412415E0740053C43DD` | 4234 |
| `strategy/plm_4b_correction_integration_r0/PROOF_OBLIGATION_MATRIX_R4.md` | `5CE51F59A5EF44AB6D42C69BAD2300E0CB4F48C56F692A3CFC5BBE76FA7535CF` | 22890 |

Frozen 27-file scientific-source aggregate: `90622AE925D6DBE9A210426DAEC2B82BD739AF05222DF0FE5118ADEB63FF32AB`.

## Internal evidence

| Relative path | SHA-256 | Bytes |
|---|---|---:|
| `audit/plm_4b_correction_integration_r0/MUTATION_AND_EXACT_TEST_REPORT.md` | `FA61698711FA4A9EB0FDB928B9F82CDDDBA0A7675D71D21D68341B30E89E3C09` | 1699 |
| `audit/plm_4b_correction_integration_r0/PROOF_IMPORT_AUDIT.md` | `9E44E0DF1137AF195E7C422E9F328308E835B198DBC1648F16EE122DC1A59A7D` | 2258 |
| `audit/plm_4b_correction_integration_r0/THEOREM_CLAIM_CONSISTENCY_AUDIT.md` | `555D9BDCD72451DE825CBB4E57EC683B5FAE216878E3C99BE73C98DF47577F73` | 1945 |
| `audit/plm_4b_correction_integration_r0/BUILD_AND_VISUAL_REPORT.md` | `C5DA7113D0C9AEE8A7A5A6C4EC338D3D0749BB064FF2AB1D77A061235F1D4F81` | 1890 |
| `audit/plm_4b_correction_integration_r0/MASTER_CANDIDATE_EQUIVALENCE.md` | `BF1339EDCF793180D087AE75E23FCD18E789EB4DAF26DAE8C47A243126671D48` | 1022 |
| `review/PLM_4B_CORRECTION_INTEGRATION_R0_RED_TEAM.md` | `64BF86527F2C1325C8EE31440D57CD875D98D0B0B2075D5D7B89082A830AB8BB` | 3426 |
| `audit/plm_4b_correction_integration_r0/FINAL_DECISION.md` | `BADB347BA591A97E4DA67C8777E6A5299EFFC6148820639C819BC6F2CADCA958` | 1164 |

## Deliverables

| Relative path | SHA-256 | Bytes |
|---|---|---:|
| `paper/master_r4/main.tex` | `4B6B9564F6B1AF0735C15982842A121FEDC0ADF73E3A20565D51BA40319A6786` | 37547 |
| `paper/master_r4/main.pdf` | `EC9AF4EF9701863D397B0A2A7C57B1BD0E49233536EB55FB21B0F7D04E197229` | 299320 |
| `paper/master_r4/MASTER_R4_QA.md` | `7D083B916B28A1728E51118008F936BC9CE21619BA6F9B48C4092A688F41A258` | 1705 |
| `paper/iclr2027_candidate_c2/main.tex` | `4B6B9564F6B1AF0735C15982842A121FEDC0ADF73E3A20565D51BA40319A6786` | 37547 |
| `paper/iclr2027_candidate_c2/main.pdf` | `A7372F5436DC2EA48F1A6499D9908FEEB9CACB604CD403CAF537E52735E20E49` | 299321 |
| `paper/iclr2027_candidate_c2/CANDIDATE_C2_QA.md` | `5A9C0E5A2ACB08111A3219F0F3B174B05C5C11BAE4E8C1357A81D314FA9E999F` | 1848 |
| `literature/references.bib` | `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37` | 236241 |

## Gate summary

- protected inputs: 34/34 exact, zero drift;
- correction validator: Master PASS, Candidate PASS;
- proof obligations: 78 closed, 77 type A and 1 field-verified type B;
- exact and mutation tests: 45/45 pass;
- final PDFs: 31 pages each, main text through page 9;
- scientific sources: 27/27 byte-identical;
- rendered pages: 31/31 pixel-identical;
- fresh independent human review: not performed and not credited.
