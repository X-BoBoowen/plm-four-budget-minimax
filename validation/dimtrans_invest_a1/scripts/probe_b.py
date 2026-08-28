"""Exact rational two-level S_d orbit envelope used by frozen Probe B."""

from __future__ import annotations

from fractions import Fraction


def balanced_h_min(s: int, d: int) -> int:
    if s < 0 or d <= 0:
        raise ValueError("s must be nonnegative and d positive")
    q, r = divmod(s, d)
    return r * (q + 1) ** 2 + (d - r) * q**2


def orbit_loss(d: int, n: int, a: Fraction, u: Fraction, v: Fraction, s: int):
    if d <= 1 or n <= 0 or not (0 <= s <= n):
        raise ValueError("invalid d, n or orbit")
    a = Fraction(a)
    h = balanced_h_min(s, d)
    a_part = Fraction(d * h - s * s, d * n * n) * u
    b_part = Fraction(d + 1, d * n * n) * (Fraction(s) - d * n * a) ** 2 * v
    return a_part + b_part


def _lines(d: int, n: int, a: Fraction):
    b = 1 - d * a
    if a <= 0 or b <= 0:
        raise ValueError("two-level mass must be interior")
    trace_a = (d - 1) * a
    trace_b = (d + 1) * a * b
    out = []
    for s in range(n + 1):
        loss_a = Fraction(d * balanced_h_min(s, d) - s * s, d * n * n)
        loss_b = Fraction(d + 1, d * n * n) * (Fraction(s) - d * n * a) ** 2
        endpoint_a = loss_a / trace_a
        endpoint_b = loss_b / trace_b
        out.append((s, endpoint_a - endpoint_b, endpoint_b))
    return out


def _lower_envelope_breakpoints(lines):
    """Exact breakpoints of the lower envelope on [0,1]."""
    x = Fraction(0)
    at_zero = min(intercept for _, _, intercept in lines)
    current = min(
        (line for line in lines if line[2] == at_zero), key=lambda item: (item[1], item[0])
    )
    breakpoints = {Fraction(0), Fraction(1)}
    while x < 1:
        _, slope, intercept = current
        crossings = []
        for candidate in lines:
            _, other_slope, other_intercept = candidate
            if other_slope >= slope:
                continue
            crossing = Fraction(other_intercept - intercept, slope - other_slope)
            if x < crossing <= 1:
                crossings.append((crossing, other_slope, candidate[0], candidate))
        if not crossings:
            break
        next_x = min(item[0] for item in crossings)
        breakpoints.add(next_x)
        values = [(m * next_x + b, m, s, (s, m, b)) for s, m, b in lines]
        envelope_value = min(item[0] for item in values)
        tied = [item for item in values if item[0] == envelope_value]
        new_current = min(tied, key=lambda item: (item[1], item[2]))[3]
        if new_current == current:
            break
        current = new_current
        x = next_x
    return sorted(breakpoints)


def exact_envelope(d: int, n: int, a: Fraction):
    a = Fraction(a)
    b = 1 - d * a
    lines = _lines(d, n, a)
    candidates = _lower_envelope_breakpoints(lines)
    scored = []
    for theta in candidates:
        values = [(s, slope * theta + intercept) for s, slope, intercept in lines]
        value = min(v for _, v in values)
        active = tuple(s for s, v in values if v == value)
        scored.append((value, -len(active), -theta, theta, active))
    _, _, _, theta, active = max(scored)
    value = min(slope * theta + intercept for _, slope, intercept in lines)
    u = theta / ((d - 1) * a)
    v = (1 - theta) / ((d + 1) * a * b)
    trace = (d - 1) * a * u + (d + 1) * a * b * v
    return {
        "d": d,
        "n": n,
        "a": a,
        "b": b,
        "theta": theta,
        "u": u,
        "v": v,
        "trace": trace,
        "value": value,
        "value_float": float(value),
        "active_s": active,
        "breakpoint_count": len(candidates),
    }

