# Terminal rules

Terminal precedence is `C > B > A`.

## Terminal A

`GENERAL FIELD-REVIEWER BLIND PACKAGE SEALED — READY FOR INDEPENDENT DISTRIBUTION`

Allowed only if the ZIP has exactly the ten whitelisted entries and passes protected-input, Candidate identity, manifest/provenance, relative-path, anonymous-PDF, neutrality, blank-form, scale-completeness, sensitive scan, isolation, standalone-use, reuse, and fresh-extraction gates.

## Terminal B

`GENERAL REVIEW PACKAGE BLINDING, SANITIZATION, OR SCHEMA FAILURE`

Required for any identity/reference/internal-material leak, unexplained sensitive hit, missing or extra entry, unsafe path, non-anonymous PDF metadata, noncontrolling Candidate, inducive or prefilled reviewer content, missing required field/scale, manifest/provenance mismatch, or standalone-use failure.

## Terminal C

`AUTHORITY OR PROTECTED-ARTIFACT DRIFT`

Required if any protected input differs from the G0 entry snapshot, including Candidate-C1-R1, Master-R3, canonical bibliography, H0/H1-R1 controls, M/S ZIPs/manifests, `DECISION_LOG.md`, or `PROJECT_STATE.md`.

## Non-credit and no-pivot boundary

Package creation is not human review and cannot replace M/S, open any reference gate, authorize contact, create submission-ready credit, modify science, or raise the formal percentage. No automatic successor phase follows any terminal.
