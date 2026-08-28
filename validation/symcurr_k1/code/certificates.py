from fractions import Fraction as F


def interval_cycle_residual(intervals):
    contains_zero = all(lower <= 0 <= upper for lower, upper in intervals)
    max_width = max((upper - lower for lower, upper in intervals), default=F(0))
    return {"contains_zero": contains_zero, "max_width": max_width}


def quadratic_schur_certificate(polynomial):
    if len(polynomial) != 3 or polynomial[0] == 0:
        raise ValueError("a genuine quadratic is required")
    leading, linear, constant = polynomial
    a1, a0 = linear / leading, constant / leading
    margins = (F(1) + a1 + a0, F(1) - a1 + a0, F(1) - a0)
    return {"stable": all(value > 0 for value in margins),
            "jury_margins": margins, "monic": (F(1), a1, a0)}


def open_box_certificate(bounds, initialization_lower, initialization_upper):
    if initialization_upper <= initialization_lower:
        raise ValueError("initialization box must have positive width")
    widths = tuple(upper - lower for lower, upper in bounds)
    open_box = all(width > 0 for width in widths)
    inside = all(initialization_lower <= lower <= upper <= initialization_upper
                 for lower, upper in bounds)
    volume = F(1)
    for width in widths:
        volume *= max(F(0), width)
    denominator = (initialization_upper - initialization_lower) ** len(bounds)
    return {"open": open_box and inside, "inside_initialization_box": inside,
            "volume": volume if inside else F(0),
            "uniform_probability": volume / denominator if inside else F(0)}
