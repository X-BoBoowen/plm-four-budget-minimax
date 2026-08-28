"""Run the frozen n=4,5,6 PLANARSEL-K1 adversarial falsifier."""

import concurrent.futures
import json
import random
from fractions import Fraction as F
from pathlib import Path

import numpy as np

import planarsel_k1_search as ps


ROOT = Path(__file__).resolve().parent


def _jsonable(value):
    if isinstance(value, F):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_jsonable(v) for v in value]
    if isinstance(value, np.generic):
        return value.item()
    return value


def _mass_atlas(n):
    points = set()
    for denominator in (12, 18, 24, 30):
        for a in range(1, denominator - 1):
            for b in range(1, denominator - a):
                c = denominator - a - b
                masses = tuple(sorted((F(a, denominator), F(b, denominator),
                                       F(c, denominator)), reverse=True))
                points.add(masses)
    points.add((F(1, 3), F(1, 3), F(1, 3)))
    points.add((F(3 * n - 2, 3 * n), F(1, 3 * n), F(1, 3 * n)))
    for denominator in (60, 120, 300, 900):
        eps = F(1, denominator)
        points.add((1 - 2 * eps, eps, eps))
        points.add(((1 - eps) / 2, (1 - eps) / 2, eps))
    rng = random.Random(20260812 + n)
    for _ in range(120):
        raw = [rng.gammavariate(0.45, 1.0) for _ in range(3)]
        total = sum(raw)
        masses = sorted((x / total for x in raw), reverse=True)
        if min(masses) > 1e-8:
            points.add(tuple(F(x).limit_denominator(100_000) for x in masses[:2])
                       + (F(0),))
    repaired = set()
    for p in points:
        p0, p1 = p[0], p[1]
        p2 = 1 - p0 - p1
        if p2 > 0:
            repaired.add((p0, p1, p2))
    return sorted(repaired, reverse=True)


def _solve(item):
    n, p = item
    out = ps.heuristic_primal_minimax(tuple(map(float, p)), n)
    out["input_p_rational"] = tuple(p)
    return out


def _rational_recheck(out):
    p = tuple(out["input_p_rational"])
    gf = out["normalized_G"]
    g = ((F(gf[0][0]).limit_denominator(10**7),
          F(gf[0][1]).limit_denominator(10**7)),
         (F(gf[0][1]).limit_denominator(10**7),
          F(gf[1][1]).limit_denominator(10**7)))
    if not ps.is_psd2(g):
        return {"status": "RATIONALIZED_G_NOT_PSD", "G": g}
    return ps.exact_falsifier_residual(p, g, out["n"])


def _corner_certificate(n):
    p = (F(3 * n - 2, 3 * n), F(1, 3 * n), F(1, 3 * n))
    w = F(n * n, 1) * p[1] / (2 * n - 1)
    alpha = {(n, 0, 0): 1 - 2 * w,
             (n - 1, 1, 0): w,
             (n - 1, 0, 1): w}
    return {"n": n, "p": p, "alpha": alpha,
            "verification": ps.verify_cd_certificate(
                p, n, alpha, F(1, 2 * n - 1))}


def _half_population_example(n, p):
    alpha = ps.half_population_certificate(p, n)
    return {"n": n, "p": p, "population_counts": tuple(2 * n * x for x in p),
            "alpha": alpha, "verification": ps.verify_cd_certificate(
                p, n, alpha, F(1, 2 * n - 1))}


def main():
    all_results = {}
    for n in (4, 5, 6):
        masses = _mass_atlas(n)
        with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(_solve, ((n, p) for p in masses),
                                    chunksize=4))
        results.sort(key=lambda x: x["value"], reverse=True)
        worst = results[0]
        exact = _rational_recheck(worst)
        all_results[str(n)] = {
            "mass_points": len(masses),
            "worst": worst,
            "top_ten": results[:10],
            "worst_exact_rational_recheck": exact,
            "strict_positive_heuristic_hits": sum(r["slack"] > 1e-9
                                                   for r in results),
            "interpretation": (
                "HEURISTIC NON-HIT ONLY; not a continuous positive theorem"
                if max(r["slack"] for r in results) <= 1e-9
                else "HEURISTIC CANDIDATE; exact proof audit required"),
        }
    payload = {
        "schema": "PLANARSEL-K1 n=4,5,6 falsifier v1",
        "seed_rule": "20260812+n",
        "evidence": "HEURISTIC_FLOAT with separately labeled rational recheck",
        "results": all_results,
    }
    (ROOT / "output" / "falsifier_summary.json").write_text(
        json.dumps(_jsonable(payload), indent=2), encoding="utf-8")

    cd = {
        "corner_certificates": {str(n): _corner_certificate(n)
                                for n in (4, 5, 6)},
        "half_population_certificates": {
            "4": _half_population_example(4, (F(1, 2), F(1, 4), F(1, 4))),
            "5": _half_population_example(5, (F(2, 5), F(3, 10), F(3, 10))),
            "6": _half_population_example(6, (F(1, 3), F(1, 3), F(1, 3))),
        },
    }
    (ROOT / "output" / "cd_checks.json").write_text(
        json.dumps(_jsonable(cd), indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
