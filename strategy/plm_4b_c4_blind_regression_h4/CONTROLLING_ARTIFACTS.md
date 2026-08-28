# H4 controlling and protected artifacts

Freeze time: `2026-08-26T14:15:13.0316445+08:00`

## Controlling manuscript

| Artifact | Required SHA-256 | H4 use |
|---|---|---|
| `paper/iclr2027_candidate_c4/main.pdf` | `F78A14D9377388B893DC7033F0308BCC62BF46F8150710E3F0DBFDB2CFA05226` | sole manuscript payload; byte-identical copy only |
| `paper/master_r6/main.pdf` | `D6C5CE86678D1E71F6BBCD2C8443EC98E3CE6BD80011206BA8668763BE5F1798` | integrity only; never packaged |
| `literature/references.bib` | `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37` | integrity only; never packaged |
| `strategy/plm_4b_p1_c4_revision_r0/FINAL_DECISION.md` | `68A06B1B304D852092DA7D5B39C094E8D7267424870887A05FCD83FCB8FD4124` | authority only; never packaged |

## Allowed authenticated primary sources

| File | Required SHA-256 | Role |
|---|---|---|
| `bartlett_bousquet_mendelson_author_version.pdf` | `43D23EF69350F3B9B42D79D9D123267EE89F6AAE83C813B9880B556F1AD0A787` | M and S |
| `jin_mackey_syrgkanis_2507.02275.pdf` | `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247` | S |
| `jin_syrgkanis_2512.17341.pdf` | `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C` | S |
| `gu_yin_cai_fan_2606.06368.pdf` | `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` | S |
| `gu_blackbox_2607.21541.pdf` | `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446` | S |
| `gu_colt_2025.pdf` | `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B` | S |

Source root is the previously authenticated non-reference-stage directory `audit/expert_s_blind_first_pass_20260824/sources/`. No H2 closed reference package is a source dependency.

## Protected authority state

- Pre-H4 `PROJECT_STATE.md`: `83CA5880253563BB15B6DBAD21ADFF87CC9F02D1D4005CEED4549A3AD8CE7A93`.
- Pre-H4 `DECISION_LOG.md`: `345AE3DBED5BC0FA6AB063D76F52561C995057AB5BA25DA6CEA94EEEFA037C65`.
- H3 protected baseline: 269 rows; pre-freeze missing 0, drift 0.
- Candidate-C1/C2/C3 packages and all earlier Master/Candidate assets remain byte-preserved.

## Closed H2 reference packages

Only these outer hashes may be read:

- M: `AED974F7767F91469BBC2F0C75C7F763AE174BD0300AAF5E3BB8A025409D09ED`.
- S: `7469D09D2FB2F88877C79D069D29315944E34B89D0927FF3D6C7980872DFF50D`.

Entry listing, opening, extraction, content reading, copying, staging, and dependency use are prohibited.

