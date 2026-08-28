"""Print independently replayable exact DIMSEL-K0 certificates as JSON."""

from __future__ import annotations

import json
from fractions import Fraction

from dimsel_k0 import certificate_for_ordered, exact_moment_residual, lower_witnesses


def encode(value):
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, tuple):
        return list(value)
    raise TypeError(type(value).__name__)


def main():
    examples = {
        "dominant": tuple(map(Fraction, ("11/20", "3/20", "3/20", "3/20"))),
        "split": tuple(map(Fraction, ("2/5", "8/25", "3/20", "13/100"))),
        "balanced": tuple(map(Fraction, ("3/10", "7/25", "23/100", "19/100"))),
    }
    chart_audit = {}
    for name, p in examples.items():
        certificate = certificate_for_ordered(p)
        chart_audit[name] = {
            "p": p,
            "selected_chart": certificate["chart"],
            "law": certificate["law"],
            "weight_sum": sum(weight for _, weight in certificate["law"]),
            "minimum_weight": min(weight for _, weight in certificate["law"]),
            "moment_residual": exact_moment_residual(p, certificate["law"]),
        }
    payload = {
        "arithmetic": "EXACT_RATIONAL",
        "chart_audit": chart_audit,
        "lower_witnesses": lower_witnesses(),
    }
    print(json.dumps(payload, indent=2, sort_keys=True, default=encode))


if __name__ == "__main__":
    main()
