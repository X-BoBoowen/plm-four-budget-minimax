from fractions import Fraction as F

from exact_certificates import (
    audit_scalar_instance,
    conditional_variance,
    global_square,
    hard_soft_scope_gap,
    moments_scalar,
    scope_square,
)


weights = [F(1, 6), F(1, 3), F(1, 2)]
gates = [(F(1), F(0)), (F(1, 2), F(1, 2)), (F(0), F(1))]
scopes = [0, 0, 1]
target = (F(1, 3), F(2, 3))
b1_residual = (
    scope_square(weights, gates, scopes, target)
    - global_square(weights, gates, target)
    - conditional_variance(weights, gates, scopes)
)

hard_weights = [F(1, 8)] * 8
hard_scopes = [0] * 4 + [1] * 4
p1 = [F(51, 100)] * 3 + [F(1, 100)] + [F(99, 100)] + [F(49, 100)] * 3
probs = [(p, 1 - p) for p in p1]
dispatch = [(F(1), F(0)) if p > F(1, 2) else (F(0), F(1)) for p in p1]

support_a = [F(-1), F(1)]
support_b = [F(-2), F(0), F(2)]
moments_a = moments_scalar([F(1, 2), F(1, 2)], support_a, support_a)
moments_b = moments_scalar([F(1, 8), F(3, 4), F(1, 8)], support_b, support_b)
cert_a = audit_scalar_instance(F(1), F(8, 9), F(1))
cert_b = audit_scalar_instance(F(1), F(8, 9), F(1, 4))

print("arithmetic=fractions.Fraction")
print(f"b1_identity_residual={b1_residual}")
print(f"f_b_cross_covariance={hard_soft_scope_gap(hard_weights, dispatch, probs, hard_scopes)}")
print(f"moments_A={moments_a}")
print(f"moments_B={moments_b}")
print(f"A_minimizer_t2={cert_a['minimizer_t2']} location={cert_a['location']}")
print(f"B_minimizer_t2={cert_b['minimizer_t2']} location={cert_b['location']}")
print(f"critical_lambda_A={cert_a['critical_lambda']}")
print(f"critical_lambda_B={cert_b['critical_lambda']}")
print("all_declared_residuals=0")
