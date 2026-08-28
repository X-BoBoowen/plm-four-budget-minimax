# H5 controlling artifacts

Freeze time: `2026-08-26T18:27:08.6078982+08:00`

## Authority and manuscript identity

| Artifact | Required SHA-256 | Use |
|---|---|---|
| `strategy/plm_4b_c5_correction_integration_r0/FINAL_DECISION.md` | `80516A3F694A9FCDE07A0BDF3E017BE708403C5AA69DA16299A2CBFA79748E4C` | H5 authority only; never packaged |
| `paper/iclr2027_candidate_c5/main.pdf` | `D8DD7EB9F01038D0AA863F78C3972950AD98B6B6225E4A69D3CF7F92E45E2259` | sole manuscript payload; byte-identical copy |
| `paper/master_r7/main.pdf` | `63A542B2D91A4C65F98044A74CAA99716CC2C8B1584B80AE10142097732E82A2` | integrity only; never packaged |
| `paper/iclr2027_candidate_c4/main.pdf` | `F78A14D9377388B893DC7033F0308BCC62BF46F8150710E3F0DBFDB2CFA05226` | protected predecessor; never packaged |
| `paper/master_r6/main.pdf` | `D6C5CE86678D1E71F6BBCD2C8443EC98E3CE6BD80011206BA8668763BE5F1798` | protected predecessor; never packaged |
| `literature/references.bib` | `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37` | canonical bibliography; never packaged |

Candidate-C5 must have 34 pages, main text on pages 1–9, references beginning on page 10, and appendix material beginning on page 11. Empty title/author metadata, no email/ORCID/project identity, and no local path are mandatory.

## Frozen source payloads outside H2

| Role | Source | Required SHA-256 |
|---|---|---|
| M | `audit/sources/primary/bartlett_bousquet_mendelson_author_version.pdf` | `43D23EF69350F3B9B42D79D9D123267EE89F6AAE83C813B9880B556F1AD0A787` |
| S | `audit/sources/primary/balakrishnan_kennedy_wasserman_2305.04116.pdf` | `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400` |
| S | `audit/expert_s_blind_first_pass_20260824/tmp/pdfs/robins_2009_publisher.pdf` | `EAD5E59666DF1C71B7EF957ADAD6A9CA8542D132B28AEE2CD90BEF23FD326BDF` |
| S | `audit/sources/primary/gu_colt_2025.pdf` | `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B` |
| S | `audit/sources/primary/gu_yin_cai_fan_2606.06368.pdf` | `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` |
| S | `audit/sources/primary/gu_blackbox_2607.21541.pdf` | `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446` |
| S | `literature/plm_4b_form_a0/sources/vanderlaan_etal2025_v2.pdf` | `B9AE8B991E476C5160F9B199DC73DACB0AFB1CDDEB120917F8A3FD3695AB7A67` |
| S | `audit/sources/primary/jin_mackey_syrgkanis_2507.02275.pdf` | `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247` |
| S | `audit/sources/primary/jin_syrgkanis_2512.17341.pdf` | `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C` |

Primary-source authorship and publication metadata are legitimate source content, not manuscript identity. No internal theorem differential, transfer audit, correction record, or answer key is a source payload.

## Closed H2 packages

Only outer existence, byte size, and SHA-256 may be checked:

- `AED974F7767F91469BBC2F0C75C7F763AE174BD0300AAF5E3BB8A025409D09ED`
- `7469D09D2FB2F88877C79D069D29315944E34B89D0927FF3D6C7980872DFF50D`

Their entries may not be listed, opened, extracted, copied, or read.

## Pre-H5 mutable-ledger hashes

- `DECISION_LOG.md`: `4499B75466C873B61D2C8684049CDCBE4619DEB4FBD5905217B8DD3E08A6AABD`.
- `PROJECT_STATE.md`: `6ED7C7263BE37F93C10965B4943C03235E6339EC9AFB9FB806CDC1836155E7B8`.

They remain byte-identical until their authorized final append/update; `PROJECT_STATE.md` is the last project file written.

