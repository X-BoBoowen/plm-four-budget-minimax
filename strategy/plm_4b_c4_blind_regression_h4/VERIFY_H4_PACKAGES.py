# PUBLIC SANITIZED DERIVATIVE: private path and identity values were replaced for publication.

from __future__ import annotations

import csv
import hashlib
import json
import re
import zipfile
from pathlib import Path, PurePosixPath

from pypdf import PdfReader


ROOT = Path(r"<SOURCE_ROOT>")
HANDOFF = ROOT / "audit" / "handoff_c4"
EVIDENCE = HANDOFF / "evidence"
CANDIDATE_SHA = "F78A14D9377388B893DC7033F0308BCC62BF46F8150710E3F0DBFDB2CFA05226"

EXPECTED = {
    "M": {
        "AI_OR_HUMAN_REVIEW_NOTICE.md", "MANUSCRIPT_HASH.txt", "PACKAGE_MANIFEST.tsv", "README.md",
        "forms/IDENTITY_MODEL_INDEPENDENCE_DECLARATION.md", "forms/ISSUE_LEDGER.md",
        "forms/MODEL_QUANTIFIER_CHECKLIST.md", "forms/PROOF_DEPENDENCY_CHECKLIST.md",
        "forms/RETURN_CHECKLIST.md", "forms/THEOREM_BY_THEOREM_VERDICT_FORM.md",
        "guides/MATHEMATICAL_AUDIT_INSTRUCTIONS.md", "manuscript/anonymous_manuscript.pdf",
        "sources/bartlett_bousquet_mendelson_primary.pdf",
    },
    "S": {
        "AI_OR_HUMAN_REVIEW_NOTICE.md", "MANUSCRIPT_HASH.txt", "PACKAGE_MANIFEST.tsv", "README.md",
        "forms/COLLISION_SEARCH_LOG.md", "forms/CONTRIBUTION_PRIOR_WORK_MATRIX.md",
        "forms/IDENTITY_MODEL_INDEPENDENCE_DECLARATION.md", "forms/ICLR_SIGNIFICANCE_FORM.md",
        "forms/ISSUE_LEDGER.md", "forms/RETURN_CHECKLIST.md", "forms/SOURCE_VERSION_TABLE.md",
        "forms/THEOREM_FIELD_COMPARISON.md", "guides/SOURCE_DOMAIN_AUDIT_INSTRUCTIONS.md",
        "manuscript/anonymous_manuscript.pdf", "sources/bartlett_bousquet_mendelson_primary.pdf",
        "sources/gu_blackbox_primary.pdf", "sources/gu_colt_primary.pdf", "sources/gu_yin_cai_fan_primary.pdf",
        "sources/jin_mackey_syrgkanis_primary.pdf", "sources/jin_syrgkanis_primary.pdf",
    },
    "G": {
        "AI_OR_HUMAN_REVIEW_NOTICE.md", "EXPERTISE_CONFLICT_MODEL_DECLARATION.md",
        "GENERAL_ICLR_REVIEW_INSTRUCTIONS.md", "ICLR_STYLE_REVIEW_FORM.md", "MANUSCRIPT_HASH.txt",
        "NOVELTY_CITATION_LOG.md", "PACKAGE_MANIFEST.tsv", "README.md", "RETURN_CHECKLIST.md",
        "TECHNICAL_ISSUE_LOG.md", "manuscript/anonymous_manuscript.pdf",
    },
}

ZIPS = {
    "M": HANDOFF / "PLM4B_C4_AUDITOR_M_BLIND_FIRST_PASS.zip",
    "S": HANDOFF / "PLM4B_C4_AUDITOR_S_BLIND_FIRST_PASS.zip",
    "G": HANDOFF / "PLM4B_C4_GENERAL_ICLR_REVIEWER_BLIND_FIRST_PASS.zip",
}

PROTOCOL = {
    "PACKAGE_PROTOCOL.md": "59AF1567C933CA45DB9B417499B1BC5120E5B3E5F62BF62565A9468072D3BA29",
    "CONTROLLING_ARTIFACTS.md": "05B3371D59BD8A624550BF80CA806B04F764D592BD74AB821C5C0F2AEFC6963F",
    "ROLE_ISOLATION_RULES.md": "25DA5E35191EE008E447B9798B98C3EE65E506205EEE990D36DB43E49BF90406",
    "AI_CREDIT_RULES.md": "80235274D86307F27EEAA4F39FDF6C08F1A4258D676D110040F6EF3756AE2D3D",
    "PORTABLE_SANITIZATION_RULES.md": "F0E3F7C9B8C7F6F37C881001CD2151AA14C150E571663DD484F7ACCFA6522C5A",
    "TERMINAL_RULES.md": "34E4DF544BBECFD8F92FBF5C565D717A478419967DD79F18D6537012473A0C39",
}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def safe(name: str) -> bool:
    path = PurePosixPath(name)
    return bool(name) and "\\" not in name and not name.startswith("/") and not re.match(r"^[A-Za-z]:", name) and all(part not in {"", ".", ".."} for part in path.parts) and str(path) == name


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def notice_disclosure_errors(text: str) -> list[str]:
    lowered = text.lower()
    requirements = {
        "provider": re.compile(r"\bprovider\b"),
        "model and version": re.compile(r"\bmodel\b.{0,40}\bversion\b", re.DOTALL),
        "session or instance identifier": re.compile(r"\b(?:session|instance)\b.{0,30}\b(?:id|identifier)\b", re.DOTALL),
        "files read": re.compile(r"\bfiles?\s+read\b"),
        "tools used": re.compile(r"\btools?\s+used\b"),
        "full raw output": re.compile(r"\bfull\s+unedited\s+raw\s+output\b"),
        "no human identity claim": re.compile(r"\bmust\s+not\s+claim\s+a\s+human\b"),
    }
    return [label for label, pattern in requirements.items() if not pattern.search(lowered)]


def main() -> None:
    errors: list[str] = []
    strategy = ROOT / "strategy" / "plm_4b_c4_blind_regression_h4"
    for name, digest in PROTOCOL.items():
        if sha(strategy / name) != digest:
            errors.append(f"protocol drift {name}")

    archive_results = []
    for role in ("M", "S", "G"):
        target = ZIPS[role]
        with zipfile.ZipFile(target, "r") as archive:
            names = archive.namelist()
            if len(names) != len(set(names)) or any(not safe(name) for name in names):
                errors.append(f"{role} unsafe or duplicate entries")
            if set(names) != EXPECTED[role]:
                errors.append(f"{role} whitelist mismatch")
            contents = {name: archive.read(name) for name in names}
        if sha_bytes(contents["manuscript/anonymous_manuscript.pdf"]) != CANDIDATE_SHA:
            errors.append(f"{role} manuscript hash mismatch")
        notice = contents["AI_OR_HUMAN_REVIEW_NOTICE.md"].decode("utf-8")
        for label in notice_disclosure_errors(notice):
            errors.append(f"{role} notice missing {label}")
        manifest_text = contents["PACKAGE_MANIFEST.tsv"].decode("utf-8")
        rows = list(csv.DictReader(manifest_text.splitlines(), delimiter="\t"))
        if len(rows) != len(EXPECTED[role]) - 1:
            errors.append(f"{role} embedded manifest row count")
        for row in rows:
            name = row["Archive relative path"]
            if name == "PACKAGE_MANIFEST.tsv" or name not in contents:
                errors.append(f"{role} embedded manifest name {name}")
                continue
            if sha_bytes(contents[name]) != row["SHA-256"] or len(contents[name]) != int(row["Bytes"]):
                errors.append(f"{role} embedded manifest mismatch {name}")
        external = read_tsv(EVIDENCE / f"{role}_EXTERNAL_MANIFEST.tsv")
        if len(external) != len(EXPECTED[role]):
            errors.append(f"{role} external manifest row count")
        for row in external:
            name = row["Archive relative path"]
            if name not in contents or sha_bytes(contents[name]) != row["SHA-256"] or len(contents[name]) != int(row["Bytes"]):
                errors.append(f"{role} external manifest mismatch {name}")
        if role == "G" and any(name.startswith("sources/") or name.startswith("forms/") for name in names):
            errors.append("G specialist material leak")
        if any("reference" in name.lower() and "REFERENCE" not in name for name in names):
            errors.append(f"{role} reference-stage-like entry")

        reader = PdfReader(ZIPS[role].open("rb")) if False else None
        fresh = EVIDENCE / "fresh_extraction_run1" / role
        fresh_names = {path.relative_to(fresh).as_posix() for path in fresh.rglob("*") if path.is_file()}
        if fresh_names != EXPECTED[role]:
            errors.append(f"{role} fresh extraction whitelist mismatch")
        for name in EXPECTED[role]:
            if sha(fresh / name) != sha_bytes(contents[name]):
                errors.append(f"{role} fresh extraction hash mismatch {name}")
        manuscript_reader = PdfReader(str(fresh / "manuscript" / "anonymous_manuscript.pdf"))
        metadata = {str(k): str(v) for k, v in (manuscript_reader.metadata or {}).items()}
        first = manuscript_reader.pages[0].extract_text() or ""
        if re.search(r"(?i)[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|ORCID", first + "\n" + "\n".join(metadata.values())):
            errors.append(f"{role} manuscript identity hit")
        archive_results.append({"role": role, "sha256": sha(target), "bytes": target.stat().st_size, "entries": len(names)})

    scan_rows = read_tsv(EVIDENCE / "SENSITIVE_SCAN.tsv")
    if not scan_rows or any(int(row["Exact hit count"]) != 0 or row["Verdict"] != "PASS" for row in scan_rows):
        errors.append("sensitive scan not clean")
    blank_rows = read_tsv(EVIDENCE / "BLANK_FORM_VERIFICATION.tsv")
    expected_blanks = {"M": "6", "S": "8", "G": "5"}
    if {row["Role"]: row["Blank forms"] for row in blank_rows} != expected_blanks or any(row["Completed review fields"] != "0" or row["Verdict"] != "PASS" for row in blank_rows):
        errors.append("blank-form verification failed")

    protected_base = read_tsv(EVIDENCE / "PROTECTED_ARTIFACT_BASELINE.tsv")
    protected_final = read_tsv(EVIDENCE / "PROTECTED_ARTIFACT_FINAL.tsv")
    if protected_base != protected_final or len(protected_base) != 278:
        errors.append("protected artifact baseline/final mismatch")
    for row in protected_final:
        path = ROOT / Path(row["Project relative path"])
        if not path.is_file() or sha(path) != row["SHA-256"] or path.stat().st_size != int(row["Bytes"]):
            errors.append(f"protected artifact drift {row['Project relative path']}")

    old_base = read_tsv(EVIDENCE / "OLD_HISTORICAL_ZIP_BASELINE.tsv")
    old_final = read_tsv(EVIDENCE / "OLD_HISTORICAL_ZIP_FINAL.tsv")
    if old_base != old_final or len(old_base) != 43:
        errors.append("historical ZIP baseline/final mismatch")
    for row in old_final:
        path = ROOT / Path(row["Project relative path"])
        if sha(path) != row["SHA-256"] or path.stat().st_size != int(row["Bytes"]):
            errors.append(f"historical ZIP drift {row['Project relative path']}")

    h2 = read_tsv(EVIDENCE / "H2_CLOSED_OUTER_HASH_AUDIT.tsv")
    if len(h2) != 2 or any(any(row[field] != "0" for field in ("Entries listed", "Opened", "Extracted", "Copied", "Content read")) for row in h2):
        errors.append("H2 closed-package access boundary failed")

    result = {
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "archives": archive_results,
        "protected_rows": len(protected_final),
        "historical_zip_rows": len(old_final),
        "h2_entry_access": 0,
        "completed_review_fields": 0,
    }
    print(json.dumps(result, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
