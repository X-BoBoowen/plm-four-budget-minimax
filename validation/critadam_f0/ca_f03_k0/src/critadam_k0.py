"""Frozen clipped-tangent family and the one allowed scaled Adam recurrence."""

from dataclasses import dataclass
from decimal import Decimal, Context, getcontext, localcontext


_PI = (
    "3.141592653589793238462643383279502884197169399375105820974944592307"
    "816406286208998628034825342117067982148086513282306647093844609550"
    "582231725359408128481117450284102701938521105559644622948954930382"
)


class DecimalMath:
    """Small stdlib-only arbitrary-precision backend for the frozen domain."""

    def __init__(self, dps):
        self.dps = dps
        self.context = Context(prec=dps + 12)
        getcontext().prec = dps + 12

    def mpf(self, value):
        return Decimal(str(value))

    @property
    def pi(self):
        with localcontext(self.context):
            return +Decimal(_PI)

    def exp(self, value):
        return self.context.exp(value)

    def sqrt(self, value):
        return self.context.sqrt(value)

    def log(self, value):
        return self.context.ln(value)

    def power(self, base, exponent):
        return self.context.power(base, exponent)

    def _sin_cos(self, value):
        with localcontext(self.context) as ctx:
            ctx.prec += 8
            x = +value
            x2 = x * x
            sin_term = x
            cos_term = Decimal(1)
            sin_sum = sin_term
            cos_sum = cos_term
            cutoff = Decimal(10) ** (-(self.dps + 6))
            n = 1
            while True:
                sin_term *= -x2 / Decimal((2 * n) * (2 * n + 1))
                cos_term *= -x2 / Decimal((2 * n - 1) * (2 * n))
                sin_sum += sin_term
                cos_sum += cos_term
                if abs(sin_term) < cutoff and abs(cos_term) < cutoff:
                    return +sin_sum, +cos_sum
                n += 1

    def sin(self, value):
        return self._sin_cos(value)[0]

    def cos(self, value):
        return self._sin_cos(value)[1]

    def tan(self, value):
        sin_value, cos_value = self._sin_cos(value)
        return sin_value / cos_value

    def asin_small(self, value):
        # K0 calls this only for exp(-kappa)<=exp(-10).
        with localcontext(self.context) as ctx:
            ctx.prec += 8
            y = +value
            y2 = y * y
            term = y
            total = term
            cutoff = Decimal(10) ** (-(self.dps + 6))
            n = 0
            while abs(term) >= cutoff:
                ratio = (
                    Decimal((2 * n + 1) ** 2)
                    / Decimal(2 * (n + 1) * (2 * n + 3))
                )
                term *= ratio * y2
                total += term
                n += 1
            return +total

    def acos(self, value):
        return self.pi / 2 - self.asin_small(value)


EVIDENCE_EXACT_ANALYTIC = "EXACT_ANALYTIC"
EVIDENCE_CERTIFIED_INTERVAL = "CERTIFIED_INTERVAL"
EVIDENCE_FLOATING_LOCATOR = "FLOATING_LOCATOR"


@dataclass(frozen=True)
class Parameters:
    ctx: object
    kappa: object
    M: object
    r: object
    a: object

    @property
    def zero(self):
        return self.ctx.mpf("0")

    @property
    def one(self):
        return self.ctx.mpf("1")

    @property
    def pi(self):
        return self.ctx.pi

    def mpf(self, value):
        return self.ctx.mpf(value)

    def sqrt(self, value):
        return self.ctx.sqrt(value)

    def tan(self, value):
        return self.ctx.tan(value)


@dataclass(frozen=True)
class ScaledState:
    # At index t, mu=m_{t-1}/M and nu=v_{t-1}/M^2.
    t: int
    x: object
    mu: object
    nu: object


@dataclass(frozen=True)
class StepRecord:
    t: int
    gradient_ratio: object
    mu: object
    nu: object
    mhat_ratio: object
    vhat_ratio: object
    direction: object
    eta: object


def parameters(kappa, dps=100):
    ctx = DecimalMath(dps)
    k = ctx.mpf(kappa)
    # exp(-k) variables avoid ever forming exp(2k) in the recurrence.
    e = ctx.exp(-k)
    r = e / ctx.sqrt(1 - e * e)
    M = 1 / r
    a = ctx.acos(e)
    return Parameters(ctx=ctx, kappa=k, M=M, r=r, a=a)


def gradient_ratio(p, x):
    """Return g_kappa(x)/M_kappa with exact clipping branches."""
    x = p.mpf(x)
    if x > p.a:
        return p.one
    if x < -p.a:
        return -p.one
    if x < 0:
        return -gradient_ratio(p, -x)
    z = p.pi / 2 - x
    return p.r / p.ctx.tan(z)


def gradient(p, x):
    return p.M * gradient_ratio(p, x)


def f_value(p, x):
    x = p.mpf(x)
    ax = abs(x)
    if ax <= p.a:
        return -p.ctx.log(p.ctx.cos(x))
    return p.kappa + p.M * (ax - p.a)


def initial_state(p):
    return ScaledState(t=1, x=p.a, mu=p.zero, nu=p.zero)


def first_step_closed_form(p):
    eta = 1 / (64 * (1 + p.kappa))
    return p.a - eta * p.M / (p.M + 1)


def _moment_direction(p, t, h, mu_prev, nu_prev):
    mu = p.mpf("0.9") * mu_prev + p.mpf("0.1") * h
    nu = p.mpf("0.999") * nu_prev + p.mpf("0.001") * h * h
    mhat_ratio = mu / (1 - p.ctx.power(p.mpf("0.9"), t))
    vhat_ratio = nu / (1 - p.ctx.power(p.mpf("0.999"), t))
    direction = mhat_ratio / (p.sqrt(vhat_ratio) + p.r)
    eta = 1 / (64 * (1 + p.kappa) * p.sqrt(t))
    return mu, nu, mhat_ratio, vhat_ratio, direction, eta


def step(p, state):
    """Advance the exact bias-corrected Adam recurrence by one oracle call."""
    t = state.t
    h = gradient_ratio(p, state.x)
    mu, nu, mhat_ratio, vhat_ratio, direction, eta = _moment_direction(
        p, t, h, state.mu, state.nu
    )
    x_next = state.x - eta * direction
    nxt = ScaledState(t=t + 1, x=x_next, mu=mu, nu=nu)
    rec = StepRecord(t, h, mu, nu, mhat_ratio, vhat_ratio, direction, eta)
    return nxt, rec


def raw_step(p, t, x, m, v):
    """Overflow-safe-parameter cross-check of the same recurrence."""
    g = gradient(p, x)
    m = p.mpf("0.9") * m + p.mpf("0.1") * g
    v = p.mpf("0.999") * v + p.mpf("0.001") * g * g
    mhat = m / (1 - p.ctx.power(p.mpf("0.9"), t))
    vhat = v / (1 - p.ctx.power(p.mpf("0.999"), t))
    eta = 1 / (64 * (1 + p.kappa) * p.sqrt(t))
    x = x - eta * mhat / (p.sqrt(vhat) + 1)
    return t + 1, x, m, v


def is_stationary(p, x):
    return abs(p.mpf(x)) <= p.pi / 4


def certificate_eligible(label):
    return label in {EVIDENCE_EXACT_ANALYTIC, EVIDENCE_CERTIFIED_INTERVAL}


def locate(p, max_calls):
    """Run a pre-registered arbitrary-precision locator, never a certificate."""
    # z=pi/2-x is the frozen overflow-safe coordinate.  q=tan(z) is a
    # redundant evaluation cache updated by the tangent addition identity.
    t = 1
    z = p.pi / 2 - p.a
    q = p.r
    mu = p.zero
    nu = p.zero
    beta1 = p.mpf("0.9")
    beta2 = p.mpf("0.999")
    beta1_power = beta1
    beta2_power = beta2
    calls = 0
    x = p.a
    hit_t = 1 if is_stationary(p, x) else None
    min_x = x
    max_abs_direction = p.zero
    while hit_t is None and calls < max_calls:
        h = p.r / q
        mu = beta1 * mu + p.mpf("0.1") * h
        nu = beta2 * nu + p.mpf("0.001") * h * h
        mhat_ratio = mu / (1 - beta1_power)
        vhat_ratio = nu / (1 - beta2_power)
        direction = mhat_ratio / (p.sqrt(vhat_ratio) + p.r)
        eta = 1 / (64 * (1 + p.kappa) * p.sqrt(t))
        displacement = eta * direction
        tan_displacement = p.tan(displacement)
        q = (q + tan_displacement) / (1 - q * tan_displacement)
        z += displacement
        t += 1
        beta1_power *= beta1
        beta2_power *= beta2
        x = p.pi / 2 - z
        calls += 1
        min_x = min(min_x, x)
        max_abs_direction = max(max_abs_direction, abs(direction))
        if is_stationary(p, x):
            hit_t = t
    return {
        "evidence": EVIDENCE_FLOATING_LOCATOR,
        "certificate_eligible": False,
        "kappa": p.kappa,
        "calls_simulated": calls,
        "hit": hit_t is not None,
        "hit_t": hit_t,
        "last_t": t,
        "last_x": x,
        "min_x": min_x,
        "max_abs_direction": max_abs_direction,
    }
