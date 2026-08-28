from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import shutil
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HANDOFF = ROOT / "audit" / "handoff_c7"
ATTEMPT = HANDOFF / "build_run_1_DO_NOT_DISTRIBUTE_UNTIL_VERIFIED"
CANDIDATE = ROOT / "paper" / "iclr2027_candidate_c7" / "main.pdf"
MASTER = ROOT / "paper" / "master_r9" / "main.pdf"
BBM = (
    ROOT
    / "audit"
    / "handoff_c6_r1"
    / "build_run_3_DO_NOT_DISTRIBUTE_UNTIL_VERIFIED"
    / "source_cache"
    / "bbm_local_rademacher_complexities.pdf"
)

CANDIDATE_SHA = "2704C99AEA3D91FC3EBC8210330CEFB473B6BF8DE3DCCE04FDF7F475519FB741"
BBM_SHA = "A638D7C42C00D5D1385AC2B19B69DD779ED96B7936F56A5B0C302ACEBC690BBF"
M_NAME = "PLM4B_C7_TARGETED_MATHEMATICAL_REGRESSION_BLIND.zip"
AC_NAME = "PLM4B_C7_FRESH_ICLR_AC_SIGNIFICANCE_BLIND.zip"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def write_tsv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    write_text(path, stream.getvalue())


AI_CREDIT = """
# Evidence and reviewer-disclosure boundary

Any response produced from this package is external AI red-team evidence only. It is not a human review and creates no independent-human audit credit. It does not automatically create novelty, priority, proof-completion, submission-readiness, acceptance, or public-release credit.

The reviewer must disclose the provider, model, exact version when available, session or instance, whether the session is fresh, any prior exposure to the manuscript, review date, internet access, and tool capabilities. The reviewer must not read the other review role's package or return before completing this review.
"""


M_README = r"""
# Independent targeted mathematical regression review

Review the enclosed anonymous manuscript from first principles. Do not infer a desired outcome. Return the completed blank forms and a verbatim copy of any accompanying analysis.

## Required scope

Audit Proposition 2, Appendix B, and their interface with Theorem 1. In particular, determine independently whether:

- every raw, clipped, zero-branch, and selected estimator is defined on every sample;
- the constant-dependency graph is acyclic and uniform over the stated model field;
- proof-only comparator slacks are separated from fixed estimator tuning;
- every population-to-empirical norm transfer is justified for the stated class;
- each event is uniform before a fitted index is substituted;
- the O and R safe branches, caps, denominators, layer-cake argument, fallback, and projection steps close;
- zero budgets, unsafe cells, every finite sample size, and the fixed-Gamma Q1 quantifier order are valid;
- the argument preserves the stated theorem field, rate, assumptions, and learner information.

For each claim, give either an independent derivation or the first unsupported step, with page and equation references. Record counterexamples even if they concern only a boundary case. Do not rely on the manuscript's conclusion or on another review.

The enclosed Bartlett--Bousquet--Mendelson paper is supplied solely for direct checking of the cited local-Rademacher transfer.
"""


AC_README = r"""
# Fresh ICLR area-chair and significance review

Evaluate the enclosed anonymous manuscript from scratch under the standards for a theory paper at ICLR. You may independently search the public internet. Do not infer a desired score or outcome, and do not rely on another review.

Answer all of the following:

1. Is there a direct or routine theorem-level collision for the current theorem field?
2. What is the actual increment supplied by O/P necessity, same-public-pair consolidation, and sequential-M1/Q1 closure?
3. How much do known budgets, fixed variance, pair-specific rules, and a cell-dependent public pair weaken significance?
4. Without using experimental preference as the deciding factor, does the paper meet the ICLR theory-paper floor?
5. Give an explicit overall score, confidence, and the strongest reject-level reason.
6. Select exactly one final judgment: `ABOVE ICLR FLOOR AS WRITTEN`; `BOUNDED POSITIONING/CLARITY REVISION NEEDED`; or `SCIENTIFIC LIFT REQUIRED`.
7. If and only if the final judgment is `SCIENTIFIC LIFT REQUIRED`, identify one strongest realistically completable bridge, and classify it as `PROVED FEASIBLE`, `WORTH VALIDATING`, or `REQUIRES MULTIPLE INDEPENDENT BREAKTHROUGHS`.

Support literature claims with exact versions and theorem locations. Complete the enclosed forms and return them without consulting the mathematical-review package or its response.
"""


DECLARATION = """
# Source, model, and session declaration

Provider:

Model:

Exact version, if available:

Session or instance identifier:

Fresh session:

Prior exposure to this manuscript:

Review date:

Internet access:

Tool capabilities used:

Other review package or response accessed:
"""


RETURN_CHECKLIST = """
# Return checklist

- [ ] All assigned forms are included.
- [ ] Every substantive judgment has a manuscript or source location.
- [ ] The source/model/session declaration is complete.
- [ ] No other review role's package or return was accessed.
- [ ] The returned files are the reviewer's original, unedited output.
"""


M_AUDIT_FORM = """
# Mathematical audit form

Reviewer response:

Proposition 2 verdict:

Appendix B verdict:

Theorem 1 interface verdict:

Estimator totality analysis:

Constant-dependency analysis:

Comparator-slack and tuning analysis:

Population-to-empirical norm analysis:

Uniform-event and fitted-index analysis:

O/R branch and tail-integration analysis:

Fallback, zero-budget, all-finite-n, and Q1 analysis:

Theorem-field, rate, assumption, or information drift:

Independent derivation or first failed step:

Verdict:

Confidence:
"""


AC_REVIEW_FORM = """
# ICLR-style review form

Summary:

Correctness:

Novelty:

Significance:

Clarity:

Theorem-field breadth:

ICLR relevance:

Strengths:

Weaknesses:

Strongest reject-level reason:

Score:

Confidence:

Final judgment:
"""


AC_SYNTHESIS = """
# Area-chair synthesis form

AC recommendation:

Technical-correctness synthesis:

Collision synthesis:

Increment over closest work:

Effect of structural restrictions:

ICLR theory-floor assessment:

Strongest reject-level concern:

Final judgment:

If scientific lift is selected, one bridge:

Feasibility classification:
"""


def populate_common(stage: Path, readme: str) -> None:
    stage.mkdir(parents=True, exist_ok=False)
    write_text(stage / "README.md", readme)
    write_text(stage / "AI_CREDIT_BOUNDARY.md", AI_CREDIT)
    manuscript = stage / "manuscript" / "candidate_c7_anonymous.pdf"
    manuscript.parent.mkdir(parents=True)
    shutil.copyfile(CANDIDATE, manuscript)


def populate_m(stage: Path) -> None:
    populate_common(stage, M_README)
    source = stage / "sources" / "bartlett_bousquet_mendelson_primary.pdf"
    source.parent.mkdir(parents=True)
    shutil.copyfile(BBM, source)
    write_text(
        stage / "sources" / "SOURCE_PROVENANCE.md",
        """
# Primary-source provenance

Title: Local Rademacher Complexities

Authors: Peter L. Bartlett; Olivier Bousquet; Shahar Mendelson

Public identifier: arXiv:math/0508275

Public retrieval URL: https://arxiv.org/pdf/math/0508275

Included-file SHA-256: A638D7C42C00D5D1385AC2B19B69DD779ED96B7936F56A5B0C302ACEBC690BBF
""",
    )
    write_text(stage / "forms" / "MATHEMATICAL_AUDIT_FORM.md", M_AUDIT_FORM)
    write_tsv(
        stage / "forms" / "ISSUE_LEDGER.tsv",
        ["issue_id", "severity", "location", "claim", "analysis", "disposition"],
        [],
    )
    write_tsv(
        stage / "forms" / "THEOREM_BY_THEOREM_VERDICT.tsv",
        ["item", "verdict", "location", "independent_check", "first_failed_step"],
        [[item, "", "", "", ""] for item in ["Proposition 2", "Appendix B", "Theorem 1 interface"]],
    )
    write_text(stage / "forms" / "SOURCE_MODEL_SESSION_DECLARATION.md", DECLARATION)
    write_text(stage / "forms" / "RETURN_CHECKLIST.md", RETURN_CHECKLIST)


def populate_ac(stage: Path) -> None:
    populate_common(stage, AC_README)
    write_text(stage / "forms" / "ICLR_REVIEW_FORM.md", AC_REVIEW_FORM)
    write_text(stage / "forms" / "AC_SYNTHESIS_FORM.md", AC_SYNTHESIS)
    write_tsv(
        stage / "forms" / "NOVELTY_COLLISION_SEARCH_LOG.tsv",
        ["query_or_source", "version", "theorem_location", "field_comparison", "collision_verdict"],
        [],
    )
    write_tsv(
        stage / "forms" / "SIGNIFICANCE_THEOREM_FIELD_TABLE.tsv",
        ["dimension", "manuscript_field", "closest_work_field", "increment", "limitation", "assessment"],
        [[item, "", "", "", "", ""] for item in [
            "O/P necessity",
            "same-public-pair consolidation",
            "sequential-M1/Q1 closure",
            "known budgets",
            "fixed variance",
            "pair-specific rule",
            "cell-dependent public pair",
        ]],
    )
    write_tsv(
        stage / "forms" / "ISSUE_LEDGER.tsv",
        ["issue_id", "severity", "location_or_source", "claim", "analysis", "disposition"],
        [],
    )
    write_text(stage / "forms" / "SOURCE_MODEL_SESSION_DECLARATION.md", DECLARATION)
    write_text(stage / "forms" / "RETURN_CHECKLIST.md", RETURN_CHECKLIST)


def add_manifests(stage: Path) -> None:
    payload = sorted(path for path in stage.rglob("*") if path.is_file())
    rows = []
    for path in payload:
        data = path.read_bytes()
        rows.append([path.relative_to(stage).as_posix(), sha256_bytes(data), str(len(data))])
    write_tsv(stage / "PACKAGE_MANIFEST.tsv", ["relative_path", "sha256", "bytes"], rows)

    files_for_sums = sorted(path for path in stage.rglob("*") if path.is_file())
    sums = "\n".join(
        f"{sha256_file(path)}  {path.relative_to(stage).as_posix()}" for path in files_for_sums
    )
    write_text(stage / "SHA256SUMS.txt", sums)


def make_zip(stage: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(p for p in stage.rglob("*") if p.is_file()):
            name = path.relative_to(stage).as_posix()
            info = zipfile.ZipInfo(name, date_time=(2026, 8, 27, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())


def write_external_manifest(path: Path, m_zip: Path, ac_zip: Path) -> None:
    write_tsv(
        path,
        ["role", "archive_name", "sha256", "bytes", "entries", "candidate_sha256"],
        [
            ["M", m_zip.name, sha256_file(m_zip), str(m_zip.stat().st_size), "12", CANDIDATE_SHA],
            ["AC", ac_zip.name, sha256_file(ac_zip), str(ac_zip.stat().st_size), "12", CANDIDATE_SHA],
        ],
    )


def assert_inputs() -> None:
    if sha256_file(CANDIDATE) != CANDIDATE_SHA:
        raise RuntimeError("Candidate-C7 hash mismatch")
    if sha256_file(MASTER) != CANDIDATE_SHA:
        raise RuntimeError("Master-R9 and Candidate-C7 PDF mismatch")
    if sha256_file(BBM) != BBM_SHA:
        raise RuntimeError("public BBM source hash mismatch")


def stage() -> dict[str, str]:
    assert_inputs()
    if ATTEMPT.exists():
        raise RuntimeError(f"attempt path already exists: {ATTEMPT}")
    m_stage = ATTEMPT / "M_staging"
    ac_stage = ATTEMPT / "AC_staging"
    populate_m(m_stage)
    populate_ac(ac_stage)
    add_manifests(m_stage)
    add_manifests(ac_stage)
    m_zip = ATTEMPT / M_NAME
    ac_zip = ATTEMPT / AC_NAME
    make_zip(m_stage, m_zip)
    make_zip(ac_stage, ac_zip)
    manifest = ATTEMPT / "EXTERNAL_PACKAGE_MANIFEST.tsv"
    write_external_manifest(manifest, m_zip, ac_zip)
    return {
        "attempt": str(ATTEMPT),
        "m_zip": str(m_zip),
        "m_sha256": sha256_file(m_zip),
        "ac_zip": str(ac_zip),
        "ac_sha256": sha256_file(ac_zip),
        "external_manifest": str(manifest),
    }


def seal() -> dict[str, str]:
    m_source = ATTEMPT / M_NAME
    ac_source = ATTEMPT / AC_NAME
    if not m_source.is_file() or not ac_source.is_file():
        raise RuntimeError("verified attempt archives are missing")
    m_final = HANDOFF / M_NAME
    ac_final = HANDOFF / AC_NAME
    external = HANDOFF / "evidence" / "EXTERNAL_PACKAGE_MANIFEST.tsv"
    if m_final.exists() or ac_final.exists() or external.exists():
        raise RuntimeError("final archive or external manifest already exists")
    shutil.copyfile(m_source, m_final)
    shutil.copyfile(ac_source, ac_final)
    write_external_manifest(external, m_final, ac_final)
    return {
        "m_zip": str(m_final),
        "m_sha256": sha256_file(m_final),
        "ac_zip": str(ac_final),
        "ac_sha256": sha256_file(ac_final),
        "external_manifest": str(external),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["stage", "seal"])
    args = parser.parse_args()
    result = stage() if args.mode == "stage" else seal()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
