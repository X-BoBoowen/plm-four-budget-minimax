from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[2]
R8 = ROOT / "paper/master_r8"
C6 = ROOT / "paper/iclr2027_candidate_c6"
R8R1 = ROOT / "paper/master_r8_r1"
C6R1 = ROOT / "paper/iclr2027_candidate_c6_r1"
HANDOFF = ROOT / "audit/handoff_c6_r1"
EVIDENCE = HANDOFF / "evidence"

EXPECTED_DIRECT = {
    ROOT / "paper/master_r8/main.pdf": "9B7EFF3546F43047E1CE5F366831C741C97DB4F3512469DEF49BA64893D9DC0A",
    ROOT / "paper/iclr2027_candidate_c6/main.pdf": "53ADA5994300F31A912E23CC1CE4107E4D349FAFF06329DD3161583FBF2AB9E3",
    ROOT / "literature/references.bib": "B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37",
    ROOT / "strategy/plm_4b_c6_integration_r0/FINAL_DECISION.md": "D0F1DFE3F060048310D48AED50D5E517FC9DA4CD96D8E2556115B00208EBC267",
    ROOT / "strategy/plm_4b_single_pair_k0/FINAL_DECISION.md": "66A0F6FC713844AFB3ADDEC2C8F1D8676A9C695640AE97E44CBF75C8DA77E3FD",
}
EXPECTED_TREES = {
    R8: (40, "B8408EA736CC014FC043A128A6D0408292D0E506B69DA6154894AE74AFC28E50"),
    C6: (41, "30AFC290C5FD8AB679E6178F4B7CD31C98C5557E039D1F49339D0C86A0D2A09E"),
    ROOT / "paper/master_r7": (39, "3F2AB6749CE2F843960C8685E3C2BC43860371E8F60F520B7EEC2CC74F566CF2"),
    ROOT / "paper/iclr2027_candidate_c5": (40, "2528BBB314060725DA9E87600BA16010C3920D82F80444413F1D9435942C1284"),
    ROOT / "strategy/plm_4b_single_pair_k0": (10, "0B1FDEA423F7F5EC08EA2D87C441453D3224F6CF0EDB1D6931162931852ABAEA"),
    ROOT / "theory/plm_4b_single_pair_k0": (8, "EF9722B9435E6F736B5349BA3C2013B84E5A3DDEE2F18E7E947E2469680448BD"),
    ROOT / "validation/plm_4b_single_pair_k0": (6, "2BCF63F8E0F1CCC974135115BFAD56BE300DE6C8B716CB886D5CB8C1897A5E74"),
}

REPLACEMENTS = {
    "D1": (
        "main.tex",
        "all five lower mechanisms are subfamilies of one pre-data finite public pair",
        "all five lower mechanisms are represented by hard-law subfamilies in the compatible-law family induced by one pre-data finite public pair",
    ),
    "D2": (
        "main.tex",
        "Proposition~\\ref{prop:same-pair-lower} supplies one cell-dependent pair containing all five lower subfamilies.",
        "Proposition~\\ref{prop:same-pair-lower} supplies one cell-dependent pair whose induced compatible-law family contains all five lower subfamilies.",
    ),
    "D3": (
        "main.tex",
        "The q/P/O/\\(ab\\)/M hard-law subfamilies all belong to this one common public pair",
        "The q/P/O/\\(ab\\)/M hard-law subfamilies all lie in the compatible-law family induced by this one common public pair",
    ),
    "D4": (
        "main.tex",
        "one fixed public pair contains all five lower mechanisms at each",
        "one fixed public pair induces a compatible-law family containing all five lower mechanisms at each",
    ),
    "D5": (
        "appendices/L_same_pair_lower.tex",
        "its measurable evaluation map is supplied by the embedded finite-block\ncharacters are measurable.",
        "its measurable evaluation map is well-defined because the embedded finite-block\ncharacters are measurable.",
    ),
}

COMMON = {
    "AI_CREDIT_NOTICE.md",
    "README.md",
    "CANDIDATE_SHA256.txt",
    "PACKAGE_MANIFEST.tsv",
    "manuscript/anonymous_manuscript.pdf",
}
EXPECTED = {
    "M": COMMON
    | {
        "sources/bartlett_bousquet_mendelson_primary.pdf",
        "forms/THEOREM_BY_THEOREM_FORM.md",
        "forms/ISSUE_LEDGER.md",
        "forms/INDEPENDENT_DERIVATION_COUNTEREXAMPLE_FORM.md",
        "forms/SOURCE_MODEL_SESSION_DECLARATION.md",
    },
    "S": COMMON
    | {
        "sources/gu_colt_open_problem_primary.pdf",
        "sources/gu_yin_cai_fan_primary.pdf",
        "sources/tame_primary.pdf",
        "sources/balakrishnan_kennedy_wasserman_primary.pdf",
        "sources/robins_et_al_primary.pdf",
        "sources/calibrated_dml_v3_primary.pdf",
        "sources/liu_mukherjee_robins_primary.pdf",
        "sources/jin_mackey_syrgkanis_primary.pdf",
        "sources/jin_syrgkanis_primary.pdf",
        "forms/THEOREM_FIELD_TABLE.md",
        "forms/COLLISION_SEARCH_LOG.md",
        "forms/NOVELTY_SIGNIFICANCE_FORM.md",
        "forms/ISSUE_LEDGER.md",
        "forms/SOURCE_MODEL_SESSION_DECLARATION.md",
    },
    "G": COMMON
    | {
        "forms/ICLR_STYLE_REVIEW_FORM.md",
        "forms/AC_STYLE_SYNTHESIS.md",
        "forms/ISSUE_LIST.md",
        "forms/SURVIVED_ATTACKS_LIST.md",
        "forms/SOURCE_MODEL_SESSION_DECLARATION.md",
    },
}
ZIPS = {
    "M": HANDOFF / "PLM4B_C6_R1_AUDITOR_M_BLIND_REGRESSION.zip",
    "S": HANDOFF / "PLM4B_C6_R1_AUDITOR_S_BLIND_REGRESSION.zip",
    "G": HANDOFF / "PLM4B_C6_R1_GENERAL_ICLR_REVIEWER_BLIND_REGRESSION.zip",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def tree_aggregate(root: Path) -> tuple[int, str]:
    rows = []
    for path in sorted((p for p in root.rglob("*") if p.is_file()), key=lambda p: p.relative_to(root).as_posix()):
        payload = path.read_bytes()
        rows.append({"path": path.relative_to(root).as_posix(), "bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest().upper()})
    blob = "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows)
    return len(rows), hashlib.sha256(blob.encode("utf-8")).hexdigest().upper()


def add(rows: list[tuple[str, bool, str]], name: str, ok: bool, detail: str = "") -> None:
    rows.append((name, ok, detail))


def protected_checks() -> list[tuple[str, bool, str]]:
    rows = []
    for path, expected in EXPECTED_DIRECT.items():
        observed = sha(path) if path.is_file() else "MISSING"
        add(rows, f"protected:file:{path.relative_to(ROOT).as_posix()}", observed == expected, observed)
    for root, (count, expected) in EXPECTED_TREES.items():
        observed = tree_aggregate(root) if root.is_dir() else (-1, "MISSING")
        add(rows, f"protected:tree:{root.relative_to(ROOT).as_posix()}", observed == (count, expected), f"{observed[0]}:{observed[1]}")
    return rows


def source_ext(path: Path) -> bool:
    return path.suffix.lower() in {".tex", ".bib", ".sty", ".bst", ".py", ".csv", ".svg", ".png", ".pdf", ".md"} and path.name not in {"main.pdf", "MASTER_R8_QA.md", "CANDIDATE_C6_QA.md", "MASTER_R8_R1_QA.md", "CANDIDATE_C6_R1_QA.md"}


def exact_diff_checks(source: Path, derived: Path) -> list[tuple[str, bool, str]]:
    rows = []
    add(rows, f"derived:exists:{derived.name}", derived.is_dir(), str(derived))
    if not derived.is_dir():
        return rows
    source_files = {p.relative_to(source).as_posix(): p for p in source.rglob("*") if p.is_file() and source_ext(p)}
    derived_files = {p.relative_to(derived).as_posix(): p for p in derived.rglob("*") if p.is_file() and source_ext(p)}
    add(rows, f"derived:file-set:{derived.name}", set(source_files) == set(derived_files), f"{len(source_files)}:{len(derived_files)}")
    changed = []
    for rel, old_path in source_files.items():
        if rel in derived_files and old_path.read_bytes() != derived_files[rel].read_bytes():
            changed.append(rel)
    add(rows, f"diff:changed-files:{derived.name}", set(changed) == {"appendices/L_same_pair_lower.tex", "main.tex"}, ",".join(sorted(changed)))
    for ident, (rel, old, new) in REPLACEMENTS.items():
        src = (source / rel).read_text(encoding="utf-8")
        dst = (derived / rel).read_text(encoding="utf-8")
        add(rows, f"diff:{ident}:source-count:{derived.name}", src.count(old) == 1 and src.count(new) == 0, f"{src.count(old)}:{src.count(new)}")
        add(rows, f"diff:{ident}:derived-count:{derived.name}", dst.count(old) == 0 and dst.count(new) == 1, f"{dst.count(old)}:{dst.count(new)}")
    main = (derived / "main.tex").read_text(encoding="utf-8")
    app = (derived / "appendices/L_same_pair_lower.tex").read_text(encoding="utf-8")
    add(rows, f"invariant:quantifier:{derived.name}", "\\forall(\\rho,n,a,s,b,t)\\ \\exists(\\Gamma^\\star,P_X^\\star)" in main)
    proposition = main.split("\\label{prop:same-pair-lower}", 1)[1].split("\\end{proposition}", 1)[0] if "\\label{prop:same-pair-lower}" in main else ""
    add(rows, f"invariant:rate:{derived.name}", "q+X" in proposition and "q+2X" not in proposition)
    add(rows, f"invariant:bibliography:{derived.name}", sha(derived / "references.bib") == sha(source / "references.bib"))
    add(rows, f"microcopy:grammar:{derived.name}", REPLACEMENTS["D5"][2] in app and REPLACEMENTS["D5"][1] not in app)
    add(rows, f"microcopy:law-pair:{derived.name}", REPLACEMENTS["D3"][2] in main and REPLACEMENTS["D3"][1] not in main)
    return rows


def build_checks(root: Path) -> list[tuple[str, bool, str]]:
    rows = []
    pdf, log = root / "main.pdf", root / "main.log"
    add(rows, f"build:pdf:{root.name}", pdf.is_file() and pdf.stat().st_size > 100_000, str(pdf))
    add(rows, f"build:log:{root.name}", log.is_file(), str(log))
    if log.is_file():
        text = log.read_text(encoding="utf-8", errors="replace")
        bad = [r"! LaTeX Error", r"Emergency stop", r"undefined references", r"undefined citations", r"Overfull \\hbox", r"Underfull \\hbox", r"Overfull \\vbox", r"Underfull \\vbox", r"LaTeX Warning", r"Package .* Warning"]
        hits = sum(len(re.findall(pattern, text, re.I)) for pattern in bad)
        add(rows, f"build:log-defects:{root.name}", hits == 0, str(hits))
    return rows


def safe_entry(name: str) -> bool:
    path = PurePosixPath(name)
    return bool(name) and "\\" not in name and not name.startswith("/") and not re.match(r"^[A-Za-z]:", name) and str(path) == name and all(part not in {"", ".", ".."} and not part.startswith(".") for part in path.parts) and not name.lower().endswith((".tmp", ".bak", ".pyc", "~"))


def completed_fields(text: str) -> int:
    count = 0
    for line in text.splitlines():
        stripped = line.strip()
        match = re.match(r"^[A-Za-z][A-Za-z0-9 /()_.-]*:\s*(\S.*)$", stripped)
        if match:
            count += 1
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [cell.strip() for cell in stripped[1:-1].split("|")]
            if cells and not all(not cell for cell in cells) and not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells) and not any(cell.lower() in {"claim", "finding", "location", "issue", "evidence", "verdict", "source", "version"} for cell in cells):
                count += sum(bool(cell) for cell in cells)
    return count


def package_checks() -> list[tuple[str, bool, str]]:
    rows = []
    candidate = C6R1 / "main.pdf"
    candidate_sha = sha(candidate) if candidate.is_file() else "MISSING"
    for role, target in ZIPS.items():
        add(rows, f"package:exists:{role}", target.is_file(), str(target))
        if not target.is_file():
            continue
        with zipfile.ZipFile(target, "r") as archive:
            names = archive.namelist()
            contents = {name: archive.read(name) for name in names}
        add(rows, f"package:whitelist:{role}", set(names) == EXPECTED[role] and len(names) == len(set(names)), f"{len(names)}:{len(EXPECTED[role])}")
        add(rows, f"package:safe:{role}", all(safe_entry(name) for name in names))
        manuscript = contents.get("manuscript/anonymous_manuscript.pdf", b"")
        add(rows, f"package:candidate:{role}", hashlib.sha256(manuscript).hexdigest().upper() == candidate_sha, hashlib.sha256(manuscript).hexdigest().upper())
        embedded = list(csv.DictReader(contents.get("PACKAGE_MANIFEST.tsv", b"").decode("utf-8").splitlines(), delimiter="\t"))
        embedded_ok = len(embedded) == len(EXPECTED[role]) - 1 and all(row["Archive relative path"] in contents and hashlib.sha256(contents[row["Archive relative path"]]).hexdigest().upper() == row["SHA-256"] and len(contents[row["Archive relative path"]]) == int(row["Bytes"]) for row in embedded)
        add(rows, f"package:embedded-manifest:{role}", embedded_ok, str(len(embedded)))
        forms = [name for name in names if name.startswith("forms/")]
        filled = sum(completed_fields(contents[name].decode("utf-8")) for name in forms)
        add(rows, f"package:blank:{role}", filled == 0, str(filled))
        notice = contents.get("AI_CREDIT_NOTICE.md", b"").decode("utf-8").lower()
        required = ("fresh external ai red-team evidence", "not independent-human", "provider", "model", "version", "session", "fresh", "prior exposure", "date", "network", "tools", "files read")
        add(rows, f"package:credit:{role}", all(token in notice for token in required))
        if role == "G":
            add(rows, "package:isolation:G", not any(name.startswith("sources/") or "THEOREM" in name or "COLLISION" in name for name in names))
        elif role == "M":
            add(rows, "package:isolation:M", sum(name.startswith("sources/") for name in names) == 1 and not any("COLLISION" in name or "ICLR_STYLE" in name for name in names))
        else:
            add(rows, "package:isolation:S", sum(name.startswith("sources/") for name in names) == 9 and not any("THEOREM_BY_THEOREM" in name or "AC_STYLE" in name for name in names))
    return rows


def mutations() -> list[tuple[str, bool, str]]:
    rows = []
    if not R8R1.is_dir():
        add(rows, "mutation:outputs-exist", False, str(R8R1))
        return rows
    with tempfile.TemporaryDirectory(prefix="plm4b_h6_mut_") as tmp:
        base = Path(tmp)
        cases = []
        for name, rel, new, old, gate in [
            ("grammar-regression", REPLACEMENTS["D5"][0], REPLACEMENTS["D5"][2], REPLACEMENTS["D5"][1], "microcopy:grammar"),
            ("law-pair-regression", REPLACEMENTS["D3"][0], REPLACEMENTS["D3"][2], REPLACEMENTS["D3"][1], "microcopy:law-pair"),
        ]:
            mutant = base / name
            shutil.copytree(R8R1, mutant)
            path = mutant / rel
            text = path.read_text(encoding="utf-8")
            path.write_text(text.replace(new, old, 1), encoding="utf-8")
            failed = {n for n, ok, _ in exact_diff_checks(R8, mutant) if not ok}
            cases.append((name, any(n.startswith(gate) for n in failed), ",".join(sorted(failed))))
        invariant_hits = []
        for name, rel, old, new, prefix in [
            ("rate", "main.tex", "\\ge c_\\rho^\\star(q+X)", "\\ge c_\\rho^\\star(q+2X)", "invariant:rate"),
            ("quantifier", "main.tex", "\\forall(\\rho,n,a,s,b,t)\\ \\exists(\\Gamma^\\star,P_X^\\star)", "\\exists(\\Gamma^\\star,P_X^\\star)\\ \\forall(\\rho,n,a,s,b,t)", "invariant:quantifier"),
            ("bibliography", "references.bib", "@", "% drift\n@", "invariant:bibliography"),
        ]:
            mutant = base / f"invariant-{name}"
            shutil.copytree(R8R1, mutant)
            path = mutant / rel
            text = path.read_text(encoding="utf-8")
            path.write_text(text.replace(old, new, 1), encoding="utf-8")
            failed = {n for n, ok, _ in exact_diff_checks(R8, mutant) if not ok}
            invariant_hits.append(any(n.startswith(prefix) for n in failed))
        cases.append(("scientific-invariant-drift", all(invariant_hits), str(invariant_hits)))
        for name, ok, detail in cases:
            add(rows, f"mutation:{name}", ok, detail)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("source", "packages", "all"), default="all")
    parser.add_argument("--mutations", action="store_true")
    args = parser.parse_args()
    rows = protected_checks()
    if args.mode in {"source", "all"}:
        rows.extend(exact_diff_checks(R8, R8R1))
        rows.extend(exact_diff_checks(R8, C6R1))
        rows.extend(build_checks(R8R1))
        rows.extend(build_checks(C6R1))
    if args.mode in {"packages", "all"}:
        rows.extend(package_checks())
    if args.mutations:
        rows.extend(mutations())
    for name, ok, detail in rows:
        print(f"{'PASS' if ok else 'FAIL'}\t{name}\t{detail}")
    passed = sum(ok for _, ok, _ in rows)
    print(f"SUMMARY\t{passed}/{len(rows)}")
    return 0 if passed == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
