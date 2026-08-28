from __future__ import annotations

import csv
import hashlib
import shutil
import zipfile
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HANDOFF = ROOT / "audit/handoff_c6_r1"
RUN = HANDOFF / "build_run_3_DO_NOT_DISTRIBUTE_UNTIL_VERIFIED"
SOURCES = RUN / "source_cache"
PENDING = RUN / "pending_zips"
STAGING = RUN / "staging"
CANDIDATE = ROOT / "paper/iclr2027_candidate_c6_r1/main.pdf"

ZIP_NAMES = {
    "M": "PLM4B_C6_R1_AUDITOR_M_BLIND_REGRESSION.zip",
    "S": "PLM4B_C6_R1_AUDITOR_S_BLIND_REGRESSION.zip",
    "G": "PLM4B_C6_R1_GENERAL_ICLR_REVIEWER_BLIND_REGRESSION.zip",
}

SOURCE_SPEC = {
    "bbm_local_rademacher_complexities.pdf": (
        "https://arxiv.org/pdf/math/0508275",
        "M",
        "bartlett_bousquet_mendelson_primary.pdf",
    ),
    "gu_colt_2025_open_problem.pdf": (
        "https://raw.githubusercontent.com/mlresearch/v291/main/assets/gu25b/gu25b.pdf",
        "S",
        "gu_colt_open_problem_primary.pdf",
    ),
    "gu_yin_cai_fan_2606.06368.pdf": (
        "https://arxiv.org/pdf/2606.06368",
        "S",
        "gu_yin_cai_fan_primary.pdf",
    ),
    "tame_2607.21541.pdf": (
        "https://arxiv.org/pdf/2607.21541",
        "S",
        "tame_primary.pdf",
    ),
    "balakrishnan_kennedy_wasserman_2305.04116.pdf": (
        "https://arxiv.org/pdf/2305.04116",
        "S",
        "balakrishnan_kennedy_wasserman_primary.pdf",
    ),
    "robins_et_al_2009_semiparametric_minimax_rates.pdf": (
        "https://research.vu.nl/ws/portalfiles/portal/2540546/230873.pdf",
        "S",
        "robins_et_al_primary.pdf",
    ),
    "calibrated_dml_2411.02771v3.pdf": (
        "https://arxiv.org/pdf/2411.02771v3",
        "S",
        "calibrated_dml_v3_primary.pdf",
    ),
    "liu_mukherjee_robins_2606.22391.pdf": (
        "https://arxiv.org/pdf/2606.22391",
        "S",
        "liu_mukherjee_robins_primary.pdf",
    ),
    "jin_mackey_syrgkanis_2507.02275.pdf": (
        "https://arxiv.org/pdf/2507.02275",
        "S",
        "jin_mackey_syrgkanis_primary.pdf",
    ),
    "jin_syrgkanis_2512.17341.pdf": (
        "https://arxiv.org/pdf/2512.17341",
        "S",
        "jin_syrgkanis_primary.pdf",
    ),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


AI_NOTICE = """# AI-credit boundary

This package is for a fresh external AI red-team evidence pass only.

The return is not independent-human evidence and creates no independent human
proof, source-audit, submission-readiness, acceptance, novelty, or priority
credit.  Do not read another reviewer's return.  Do not infer an expected
answer from the package structure.

The source/model/session declaration must disclose provider, model, exact
version when available, session or instance identifier, whether the session is
fresh, prior exposure, date, network capability, tools capability, files read,
and confirmation that every file read is listed.
"""

DECLARATION = """# Source, model, and session declaration

Provider:

Model:

Exact version if available:

Session or instance identifier:

Fresh session:

Prior exposure to this manuscript or project:

Review date:

Network capability:

Tool capability:

Files read:

Other reviewer returns read:
"""

ISSUE_FORM = """# Blank issue ledger

Issue identifier:

Severity:

Claim or theorem:

Page and equation or line location:

Independent reasoning:

First failing step:

Evidence:

Disposition:
"""

M_README = """# Mathematical correctness blind regression

Read the anonymous manuscript and the supplied Bartlett--Bousquet--Mendelson
primary paper from scratch.  Complete every blank form.  Do not seek or use
prior reviews, correction histories, internal decisions, or another role's
materials.

Independently audit the Proposition 3 quantifier order, the distinction between
a public pair and its induced compatible-law family, the Appendix L four-band
construction, class and difference-class counting, Massart constants,
zero-budget collapse, off-class approximation, the richer-pair reduction for
arbitrary estimators, the small-branch q splice, the same-pair maximum-to-sum
assembly, and regression of the original q/P/O/ab/M lower and upper proofs.

Return the completed declaration and forms together with any independent
derivation or counterexample.  Report the first unsupported step rather than
guessing an intended answer.
"""

M_THEOREMS = """# Blank theorem-by-theorem audit form

Complete H1 through H12 independently.

## H1

Statement audited:

Verdict:

Derivation or first failure:

## H2

Statement audited:

Verdict:

Derivation or first failure:

## H3

Statement audited:

Verdict:

Derivation or first failure:

## H4

Statement audited:

Verdict:

Derivation or first failure:

## H5

Statement audited:

Verdict:

Derivation or first failure:

## H6

Statement audited:

Verdict:

Derivation or first failure:

## H7

Statement audited:

Verdict:

Derivation or first failure:

## H8

Statement audited:

Verdict:

Derivation or first failure:

## H9

Statement audited:

Verdict:

Derivation or first failure:

## H10

Statement audited:

Verdict:

Derivation or first failure:

## H11

Statement audited:

Verdict:

Derivation or first failure:

## H12

Statement audited:

Verdict:

Derivation or first failure:

Overall verdict:

Confidence:
"""

M_DERIVATION = """# Blank independent derivation or counterexample form

Target result:

Assumptions used:

Independent derivation:

Boundary cases checked:

Counterexample construction if any:

Exact first failing implication if any:

Effect on the main theorem:
"""

S_README = """# Source, novelty, and ICLR-significance blind regression

Read the anonymous manuscript and all nine supplied primary full texts from
scratch.  Complete every blank form.  The source PDFs are evidence, not an
answer key.  Do not seek or use prior reviews, internal source adjudications,
correction histories, old scores, or another role's materials.

Determine whether a complete theorem collision exists; whether O/P necessity
is a substantive increment; whether the same-pair result removes the objection
that unrelated problems were assembled; whether an engineered cell-dependent
pair keeps the contribution below the ICLR bar; whether the Gu, TAME,
Calibrated-DML, Liu, Robins, and Jin theorem fields are described accurately;
and assign an independent ICLR score and confidence.

Log the exact version and theorem location for every source actually checked.
Return the completed forms without rewriting the manuscript.
"""

S_THEOREM_FIELD = """# Blank theorem-field table

Source:

Version checked:

Theorem identifier and location:

Input model:

Public information:

Estimator class:

Assumptions:

Quantifiers:

Loss:

Conclusion:

Relationship to the anonymous manuscript:
"""

S_COLLISION = """# Blank collision-search log

Query or source:

Date checked:

Version:

Theorem location:

Potential collision:

Field-level comparison:

Direct, routine, partial, or no collision:

Evidence link or supplied filename:
"""

S_NOVELTY = """# Blank novelty and significance form

Complete theorem collision:

O/P necessity increment:

Same-pair strengthening:

Effect of engineered cell-dependent classes:

Theorem-field breadth:

ICLR relevance:

Overall score from 1 to 10:

Confidence from 1 to 5:

Strongest rejection case:

Strongest acceptance case:
"""

G_README = """# General ICLR and Area-Chair blind regression

Review the anonymous manuscript from scratch using only this package.  Do not
seek or use specialist packets, primary-source answer keys, prior reviews,
correction histories, internal decisions, old scores, or another reviewer's
return.

Judge correctness, novelty, significance, clarity, theorem-field breadth, and
ICLR relevance.  Identify the strongest reject-level flaw, provide an overall
score from 1 to 10 and confidence from 1 to 5, and give an Area-Chair-style
accept or reject posture.  Record attacks that the paper survives as well as
issues that remain.
"""

G_REVIEW = """# Blank ICLR-style review form

Summary:

Correctness:

Novelty:

Significance:

Clarity:

Theorem-field breadth:

ICLR relevance:

Strengths:

Weaknesses:

Questions:

Strongest reject-level flaw:

Overall score from 1 to 10:

Confidence from 1 to 5:
"""

G_AC = """# Blank Area-Chair-style synthesis

Correctness posture:

Contribution posture:

Reviewer-disagreement analysis:

Decisive consideration:

Accept or reject posture:

Confidence:
"""

G_ATTACKS = """# Blank survived-attacks list

Attack:

Evidence checked:

Why survived or not survived:

Residual concern:
"""


def role_files(role: str) -> dict[str, str]:
    common = {
        "AI_CREDIT_NOTICE.md": AI_NOTICE,
        "forms/SOURCE_MODEL_SESSION_DECLARATION.md": DECLARATION,
    }
    if role == "M":
        return common | {
            "README.md": M_README,
            "forms/THEOREM_BY_THEOREM_FORM.md": M_THEOREMS,
            "forms/ISSUE_LEDGER.md": ISSUE_FORM,
            "forms/INDEPENDENT_DERIVATION_COUNTEREXAMPLE_FORM.md": M_DERIVATION,
        }
    if role == "S":
        return common | {
            "README.md": S_README,
            "forms/THEOREM_FIELD_TABLE.md": S_THEOREM_FIELD,
            "forms/COLLISION_SEARCH_LOG.md": S_COLLISION,
            "forms/NOVELTY_SIGNIFICANCE_FORM.md": S_NOVELTY,
            "forms/ISSUE_LEDGER.md": ISSUE_FORM,
        }
    return common | {
        "README.md": G_README,
        "forms/ICLR_STYLE_REVIEW_FORM.md": G_REVIEW,
        "forms/AC_STYLE_SYNTHESIS.md": G_AC,
        "forms/ISSUE_LIST.md": ISSUE_FORM,
        "forms/SURVIVED_ATTACKS_LIST.md": G_ATTACKS,
    }


def stage_role(role: str) -> Path:
    stage = STAGING / role
    if stage.exists() and any(stage.rglob("*")):
        raise RuntimeError(f"refusing to overwrite nonempty staging tree: {stage}")
    stage.mkdir(parents=True, exist_ok=True)
    for rel, content in role_files(role).items():
        write(stage / rel, content)
    manuscript = stage / "manuscript/anonymous_manuscript.pdf"
    manuscript.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(CANDIDATE, manuscript)
    write(stage / "CANDIDATE_SHA256.txt", f"SHA-256  {sha(manuscript)}  manuscript/anonymous_manuscript.pdf")
    for source_name, (_, source_role, archive_name) in SOURCE_SPEC.items():
        if source_role != role:
            continue
        source = SOURCES / source_name
        if not source.is_file() or source.read_bytes()[:5] != b"%PDF-":
            raise RuntimeError(f"missing or invalid source payload: {source}")
        target = stage / "sources" / archive_name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    rows = []
    for path in sorted((p for p in stage.rglob("*") if p.is_file()), key=lambda p: p.relative_to(stage).as_posix()):
        rel = path.relative_to(stage).as_posix()
        rows.append((rel, path.stat().st_size, sha(path)))
    manifest = stage / "PACKAGE_MANIFEST.tsv"
    with manifest.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["Archive relative path", "Bytes", "SHA-256"])
        writer.writerows(rows)
    return stage


def make_zip(role: str, stage: Path) -> Path:
    PENDING.mkdir(parents=True, exist_ok=True)
    target = PENDING / ZIP_NAMES[role]
    if target.exists():
        raise RuntimeError(f"refusing to overwrite pending archive: {target}")
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted((p for p in stage.rglob("*") if p.is_file()), key=lambda p: p.relative_to(stage).as_posix()):
            rel = path.relative_to(stage).as_posix()
            info = zipfile.ZipInfo(rel, date_time=(2026, 8, 26, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return target


def write_external_ledgers(zips: dict[str, Path]) -> None:
    provenance = RUN / "SOURCE_PROVENANCE.tsv"
    with provenance.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["Role", "Public official URL", "Retrieved at", "Cache filename", "Archive filename", "Bytes", "SHA-256"])
        for cache_name, (url, role, archive_name) in SOURCE_SPEC.items():
            source = SOURCES / cache_name
            retrieved = datetime.fromtimestamp(source.stat().st_mtime).astimezone().isoformat()
            writer.writerow([role, url, retrieved, cache_name, archive_name, source.stat().st_size, sha(source)])
    external = RUN / "PENDING_ARCHIVE_MANIFEST.tsv"
    with external.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["Role", "Pending relative path", "Bytes", "SHA-256"])
        for role in ("M", "S", "G"):
            path = zips[role]
            writer.writerow([role, path.relative_to(ROOT).as_posix(), path.stat().st_size, sha(path)])


def main() -> int:
    if not CANDIDATE.is_file():
        raise RuntimeError(f"missing Candidate PDF: {CANDIDATE}")
    zips: dict[str, Path] = {}
    for role in ("M", "S", "G"):
        stage = stage_role(role)
        zips[role] = make_zip(role, stage)
        print(f"BUILT\t{role}\t{zips[role]}\t{sha(zips[role])}")
    write_external_ledgers(zips)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
