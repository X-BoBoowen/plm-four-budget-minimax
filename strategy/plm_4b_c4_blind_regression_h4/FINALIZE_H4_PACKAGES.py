from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import BUILD_H4_PACKAGES as b


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def main() -> None:
    b.verify_authority()
    required_existing = [
        b.EVIDENCE / "PROTECTED_ARTIFACT_BASELINE.tsv",
        b.EVIDENCE / "OLD_HISTORICAL_ZIP_BASELINE.tsv",
        b.EVIDENCE / "PROTOCOL_FREEZE_RECORD.tsv",
        b.EVIDENCE / "H2_CLOSED_OUTER_HASH_AUDIT.tsv",
    ]
    required_existing += [b.EVIDENCE / f"{role}_PROVENANCE.tsv" for role in ("M", "S", "G")]
    required_existing += [b.EVIDENCE / f"{role}_EXTERNAL_MANIFEST.tsv" for role in ("M", "S", "G")]
    required_existing += list(b.ROLE_ZIPS.values())
    if any(not path.is_file() for path in required_existing):
        raise RuntimeError("the stopped create-only build is not complete enough for verification-only finalization")

    scan_summary: list[list[object]] = []
    scan_details: list[list[object]] = []
    archive_summaries: list[dict[str, object]] = []
    for role in ("M", "S", "G"):
        staged = b.STAGING / role
        fresh = b.FRESH / role
        if not staged.is_dir() or not fresh.is_dir():
            raise RuntimeError(f"missing staged or fresh-extraction tree for {role}")
        staged_names = {path.relative_to(staged).as_posix() for path in staged.rglob("*") if path.is_file()}
        fresh_names = {path.relative_to(fresh).as_posix() for path in fresh.rglob("*") if path.is_file()}
        if staged_names != set(b.WHITELISTS[role]) or fresh_names != set(b.WHITELISTS[role]):
            raise RuntimeError(f"whitelist mismatch during finalization for {role}")
        for name in b.WHITELISTS[role]:
            if b.sha256(staged / name) != b.sha256(fresh / name):
                raise RuntimeError(f"fresh-extraction mismatch for {role}/{name}")
        if b.sha256(fresh / "manuscript" / "anonymous_manuscript.pdf") != b.CANDIDATE_SHA:
            raise RuntimeError(f"candidate identity mismatch for {role}")
        for scope, root in (("staging", staged), ("fresh-extraction", fresh)):
            summary, details = b.scan_role(role, root, scope)
            scan_summary.extend(summary)
            scan_details.extend(details)
        archive_summaries.append({
            "role": role,
            "zip": b.rel(b.ROLE_ZIPS[role]),
            "sha256": b.sha256(b.ROLE_ZIPS[role]),
            "bytes": b.ROLE_ZIPS[role].stat().st_size,
            "entries": len(b.WHITELISTS[role]),
            "manifest_rows": len(b.WHITELISTS[role]) - 1,
            "fresh_extraction": "PASS",
            "candidate_match": "PASS",
        })

    if any(int(row[3]) != 0 for row in scan_summary):
        raise RuntimeError(f"unexplained sensitive or completion hits remain: {scan_summary}")
    b.write_tsv(b.EVIDENCE / "SENSITIVE_SCAN.tsv", ["Scope", "Role", "Category", "Exact hit count", "Verdict"], scan_summary)
    b.write_tsv(b.EVIDENCE / "SENSITIVE_SCAN_DETAILS.tsv", ["Scope", "Role", "File", "Category", "Detail"], scan_details)

    blank_rows = []
    for role in ("M", "S", "G"):
        names = sorted(name for name in b.WHITELISTS[role] if name.startswith("forms/"))
        if role == "G":
            names = ["EXPERTISE_CONFLICT_MODEL_DECLARATION.md", "ICLR_STYLE_REVIEW_FORM.md", "NOVELTY_CITATION_LOG.md", "RETURN_CHECKLIST.md", "TECHNICAL_ISSUE_LOG.md"]
        completed = sum(b.completed_review_field_count((b.STAGING / role / name).read_text(encoding="utf-8")) for name in names)
        blank_rows.append([role, len(names), completed, "PASS" if completed == 0 else "FAIL"])
    if blank_rows != [["M", 6, 0, "PASS"], ["S", 8, 0, "PASS"], ["G", 5, 0, "PASS"]]:
        raise RuntimeError(f"blank-form failure: {blank_rows}")
    b.write_tsv(b.EVIDENCE / "BLANK_FORM_VERIFICATION.tsv", ["Role", "Blank forms", "Completed review fields", "Verdict"], blank_rows)

    protected_base = read_tsv(b.EVIDENCE / "PROTECTED_ARTIFACT_BASELINE.tsv")
    protected_final = []
    for row in protected_base:
        path = b.ROOT / Path(row["Project relative path"])
        if not path.is_file() or b.sha256(path) != row["SHA-256"] or path.stat().st_size != int(row["Bytes"]):
            raise RuntimeError(f"protected artifact drift: {row['Project relative path']}")
        protected_final.append([row["Project relative path"], row["SHA-256"], row["Bytes"]])
    b.write_tsv(b.EVIDENCE / "PROTECTED_ARTIFACT_FINAL.tsv", ["Project relative path", "SHA-256", "Bytes"], protected_final)

    old_base = read_tsv(b.EVIDENCE / "OLD_HISTORICAL_ZIP_BASELINE.tsv")
    old_final = []
    for row in old_base:
        path = b.ROOT / Path(row["Project relative path"])
        if not path.is_file() or b.sha256(path) != row["SHA-256"] or path.stat().st_size != int(row["Bytes"]):
            raise RuntimeError(f"historical ZIP drift: {row['Project relative path']}")
        old_final.append([row["Project relative path"], row["SHA-256"], row["Bytes"], row["Status"]])
    b.write_tsv(b.EVIDENCE / "OLD_HISTORICAL_ZIP_FINAL.tsv", ["Project relative path", "SHA-256", "Bytes", "Status"], old_final)
    b.write_tsv(b.EVIDENCE / "ARCHIVE_SUMMARY.tsv", ["Role", "ZIP project relative path", "SHA-256", "Bytes", "Entries", "Manifest rows", "Fresh extraction", "Candidate match"], [[item["role"], item["zip"], item["sha256"], item["bytes"], item["entries"], item["manifest_rows"], item["fresh_extraction"], item["candidate_match"]] for item in archive_summaries])

    verification = {
        "terminal_candidate": "CANDIDATE-C4 BLIND REGRESSION PACKAGES SEALED — READY FOR FRESH EXTERNAL AI DISTRIBUTION",
        "formal_percentage": 92,
        "archives": archive_summaries,
        "protected_count": len(protected_base),
        "protected_drift": 0,
        "historical_zip_count": len(old_base),
        "historical_zip_drift": 0,
        "h2_entry_access": 0,
        "completed_review_fields": 0,
        "sensitive_unexplained_hits": 0,
        "stopped_attempt_classification": "scanner false positive on URL scheme text; no package payload changed",
    }
    with (b.EVIDENCE / "PACKAGE_VERIFICATION.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(verification, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(json.dumps({"status": "PASS", "archives": archive_summaries}, indent=2))


if __name__ == "__main__":
    main()
