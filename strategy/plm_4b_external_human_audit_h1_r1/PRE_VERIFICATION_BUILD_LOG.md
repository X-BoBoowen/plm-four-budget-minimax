# Pre-verification build log

## Candidate build 0 — discarded before acceptance

- Status: `DISCARDED BEFORE FORMAL SANITIZATION OR FRESH-EXTRACTION VERIFICATION`.
- Reason: the archive-local provenance rows used the common staging derivative as the reported source path while assigning upstream transformation rule IDs. The bytes and source hashes were internally consistent, but the chain representation did not directly name the authoritative upstream source required by H1-R1.
- Scope: generated H1-R1 staging role trees, ZIP candidates, and their external manifests only.
- Scientific impact: none.
- Protected-artifact impact: none.
- Sensitive-information finding: none; the formal package-wide scan had not begun.
- Resolution: discard candidate build 0; rebuild from the same frozen whitelist with separate `Source` and `CopySource` fields so the public provenance row names the authoritative upstream source and the copy operation still uses the independently hashed portable derivative.
- Release status: candidate build 0 was never released and is not an accepted handoff artifact.
