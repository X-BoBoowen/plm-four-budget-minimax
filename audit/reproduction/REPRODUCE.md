# Reproduction entry point

Run from a PowerShell prompt at the repository root:

```powershell
& .\audit\reproduction\run_all.ps1
```

The script creates a new timestamped directory under `audit/reproduction/runs/`; it does not build inside or edit the protected manuscript trees. It verifies protected hashes, scans source integrity, runs the registered exact P/O/ab/M and mutation tests, compiles copies of both manuscripts, and renders every rebuilt PDF page to PNG.

Optional diagnostic switches are `-SkipBuild` and `-SkipRender`. A skipped step must be recorded as not performed, never as passed.

After automation, a human must visually inspect every rendered page, reconstruct the proof steps in H1–H12, and audit the source packet. No command output constitutes human verification.
