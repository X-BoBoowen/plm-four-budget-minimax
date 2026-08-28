"""Run the frozen exact finite falsifier for budgets n=4,...,20."""

import json
from fractions import Fraction as F
from pathlib import Path

from planarsel_k2_certificates import (
    adversarial_mass_frame,
    exact_falsifier_residual,
    n4_core_certificate,
    rare_face_certificate,
    rational_geometry_frame,
    verify_cd_certificate,
)


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(key): encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def compact_result(result):
    return {
        "p": result["p"],
        "G": result["G"],
        "G_psd": result["G_psd"],
        "trace_GM": result["trace_GM"],
        "minimum": result["minimum"],
        "target": result["target"],
        "slack": result["slack"],
        "normalized_value": result["minimum"] / result["trace_GM"],
        "active_counts": result["active_counts"],
        "checked_count_vectors": len(result["all_values"]),
        "is_counterexample": result["is_counterexample"],
        "evidence": result["evidence"],
    }


def main():
    output_dir = Path(__file__).with_name("output")
    output_dir.mkdir(exist_ok=True)
    geometries = rational_geometry_frame()
    summary = {
        "protocol_sha256": "1EE8E22C85065C5DB38E1481AF00082D0696FB731FDE15D523DFBD2BA92A5307",
        "search_role": "exact finite falsifier; non-hit is not a theorem",
        "geometry_count": len(geometries),
        "budgets": {},
        "promoted_counterexamples": [],
        "evidence": "EXACT_RATIONAL_FINITE_SEARCH",
    }
    for n in range(4, 21):
        masses = adversarial_mass_frame(n)
        worst = None
        for p in masses:
            for geometry in geometries:
                result = exact_falsifier_residual(p, geometry, n)
                if worst is None:
                    worst = result
                else:
                    lhs = result["minimum"] * worst["trace_GM"]
                    rhs = worst["minimum"] * result["trace_GM"]
                    if lhs > rhs:
                        worst = result
                if result["is_counterexample"]:
                    summary["promoted_counterexamples"].append(compact_result(result))
        summary["budgets"][str(n)] = {
            "mass_count": len(masses),
            "geometry_count": len(geometries),
            "finite_pairs_checked": len(masses) * len(geometries),
            "count_vectors_per_pair": len(worst["all_values"]),
            "worst": compact_result(worst),
        }

    exact_checks = {
        "rare_face": [],
        "n4_core": [],
        "evidence": "EXACT_RATIONAL_REGRESSION",
    }
    rare_cases = [
        (4, (F(11, 20), F(13, 40), F(1, 8))),
        (5, (F(3, 5), F(3, 10), F(1, 10))),
        (7, (F(9, 14), F(2, 7), F(1, 14))),
        (20, (F(13, 20), F(13, 40), F(1, 40))),
    ]
    for n, p in rare_cases:
        certificate = rare_face_certificate(p, n)
        exact_checks["rare_face"].append({
            "n": n,
            "p": p,
            "valid": certificate["valid"],
            "counts": certificate["counts"],
            "weights": certificate["weights"],
            "moment_matrix": certificate["moment_matrix"],
            "slack_matrix": certificate["slack_matrix"],
            "scalar_margin": certificate["scalar_margin"],
        })
    core_cases = [
        (F(3, 4), F(1, 8), F(1, 8)),
        (F(1, 2), F(3, 8), F(1, 8)),
        (F(1, 3), F(1, 3), F(1, 3)),
        (F(9, 20), F(3, 10), F(1, 4)),
    ]
    for p in core_cases:
        alpha = n4_core_certificate(p)
        audit = verify_cd_certificate(p, 4, alpha, F(1, 7))
        exact_checks["n4_core"].append({
            "p": p,
            "alpha": [[count, weight] for count, weight in alpha.items()],
            "valid": audit["valid"],
            "moment_matrix": audit["moment_matrix"],
            "slack_matrix": audit["slack_matrix"],
            "slack_determinant": audit["slack_determinant"],
        })

    (output_dir / "extended_falsifier.json").write_text(
        json.dumps(encode(summary), indent=2, sort_keys=True), encoding="utf-8")
    (output_dir / "exact_certificates.json").write_text(
        json.dumps(encode(exact_checks), indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "budgets": len(summary["budgets"]),
        "geometries": len(geometries),
        "promoted_counterexamples": len(summary["promoted_counterexamples"]),
        "rare_checks": len(exact_checks["rare_face"]),
        "core_checks": len(exact_checks["n4_core"]),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
