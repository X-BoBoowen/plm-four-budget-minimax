> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

# Frozen reproduction environment

- Operating system used for H0 checks: Windows, PowerShell 7.
- TeX engine: project-local Tectonic 0.17.0 at `validation/tools/tectonic/bin/tectonic.exe`.
- Font configuration: `validation/plm_4b_proof_complete_r1/fonts.conf` via `FONTCONFIG_FILE`.
- Python: bundled CPython at `<WINDOWS_USER_PROFILE>/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
- PDF rasterizer: bundled Poppler `pdftoppm.exe` under the Codex primary runtime.
- Styles: the protected local ICLR 2027 style files in each manuscript copy.
- Network: not required for the registered mathematical tests or local rebuild once Tectonic resources are cached. Source/policy acquisition is separately hashed.

Machine-specific absolute runtime paths in `run_all.ps1` may be changed only to point to equivalent executables. Such a change affects the reproduction environment, not the protected scientific artifacts, and must be recorded in the command ledger.
