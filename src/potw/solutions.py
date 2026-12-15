"""Executable reference solutions for all 52 weekly problems.

Each function recomputes the answer from the numbers stated in the problem.
Symbolic answers (for example ``7*pi/3`` or the pair ``(3, 2)``) are returned
numerically so that they can be compared with tolerances.
"""

from __future__ import annotations

import math


def p001() -> float:
    # 60 cells in series, 0.70 V each, 50 A.
    return 0.70 * 60 * 50 / 1000


def p002() -> float:
    # Gradient descent on f(x) = x^2: x1 = x0 - eta * 2*x0.
    x0, eta = 3.0, 0.1
    return x0 - eta * (2 * x0)


def p003() -> int:
    # Smallest positive n with n = 2 (mod 3) and n = 3 (mod 5).
    n = 1
    while not (n % 3 == 2 and n % 5 == 3):
        n += 1
    return n


def p004() -> float:
    # 1.5 kW electrical from 0.10 kg/h H2 at 33.3 kWh/kg LHV, in percent.
    electrical_kw = 1.5
    hydrogen_kg_per_h = 0.10
    lhv_kwh_per_kg = 33.3
    chemical_kw = hydrogen_kg_per_h * lhv_kwh_per_kg
    return 100 * electrical_kw / chemical_kw


def p005() -> float:
    # Softmax on logits [1, 2, 3]; probability of the third class.
    logits = [1.0, 2.0, 3.0]
    exps = [math.exp(z) for z in logits]
    return exps[2] / sum(exps)


def p006() -> float:
    # Two fair six-sided dice: P(sum = 7).
    favourable = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 7)
    return favourable / 36


def p007() -> float:
    # 2.0 MW for one hour produces 40 kg H2.
    power_kw = 2.0 * 1000
    mass_kg = 40.0
    return (power_kw * 1.0) / mass_kg


def p008() -> float:
    # Sigmoid at z = 2.
    return 1.0 / (1.0 + math.exp(-2.0))


def p009() -> float:
    # Right triangle with perpendicular legs 9 and 12.
    return 0.5 * 9 * 12


def p010() -> float:
    # 30 kW load, PF corrected from 0.75 to 0.95.
    p = 30.0
    q_initial = p * math.tan(math.acos(0.75))
    q_target = p * math.tan(math.acos(0.95))
    return q_initial - q_target


def p011() -> float:
    # Binary cross-entropy for y = 1, p_hat = 0.8.
    y, p_hat = 1, 0.8
    return -(y * math.log(p_hat) + (1 - y) * math.log(1 - p_hat))


def p012() -> float:
    # Integral of 3 x^2 from 0 to 2: [x^3]_0^2.
    a, b = 0.0, 2.0
    return b**3 - a**3


def p013() -> float:
    # 12 V, 100 Ah battery at 90% depth of discharge.
    voltage_v = 12.0
    capacity_ah = 100.0
    dod = 0.90
    return voltage_v * capacity_ah * dod / 1000


def p014() -> int:
    # Perceptron output with weights [2, -1, 1], bias -1, input [1, 1, 2].
    w = [2, -1, 1]
    b = -1
    x = [1, 1, 2]
    z = sum(wi * xi for wi, xi in zip(w, x)) + b
    return 1 if z >= 0 else 0


def p015() -> float:
    # Larger eigenvalue of [[4, 1], [2, 3]].
    a, b, c, d = 4, 1, 2, 3
    trace = a + d
    det = a * d - b * c
    disc = math.sqrt(trace * trace - 4 * det)
    return (trace + disc) / 2


def p016() -> float:
    # 100 kW delivered at 10 kV over 2 ohm, efficiency in percent.
    p_load = 100_000.0
    v = 10_000.0
    r = 2.0
    current = p_load / v
    loss = current**2 * r
    return 100 * p_load / (p_load + loss)


def p017() -> float:
    # F1 score from TP=40, FP=10, FN=20.
    tp, fp, fn = 40, 10, 20
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    return 2 * precision * recall / (precision + recall)


def p018() -> int:
    # Distinct arrangements of the 5 distinct letters of GENOA.
    return math.factorial(5)


def p019() -> float:
    # 450 W panel, 4.5 peak-sun-hours, performance ratio 0.80.
    rated_kw = 450 / 1000
    peak_sun_hours = 4.5
    pr = 0.80
    return rated_kw * peak_sun_hours * pr


def p020() -> float:
    # dL/dw for L = 1/2 (w x - t)^2 at w=2, x=3, t=5.
    w, x, t = 2.0, 3.0, 5.0
    return (w * x - t) * x


def p021() -> int:
    # 7^100 mod 5.
    return pow(7, 100, 5)


def p022() -> float:
    # 50 kVA three-phase transformer, 400 V line-to-line.
    s_va = 50_000.0
    v_ll = 400.0
    return s_va / (math.sqrt(3) * v_ll)


def p023() -> float:
    # Scaled dot-product attention score for q=[1,2], k=[3,4], d_k=2.
    q = [1.0, 2.0]
    k = [3.0, 4.0]
    d_k = 2
    dot = sum(qi * ki for qi, ki in zip(q, k))
    return dot / math.sqrt(d_k)


def p024() -> float:
    # Expected tosses until first head with p = 1/2.
    p = 0.5
    return 1.0 / p


def p025() -> float:
    # Number of H2 molecules in 1 kg: (1000 / M) * N_A.
    mass_g = 1000.0
    molar_mass = 2.016
    n_a = 6.022e23
    return (mass_g / molar_mass) * n_a


def p026() -> float:
    # L2 penalty lambda * ||w||^2 for w=[3,4], lambda=0.01.
    w = [3, 4]
    lam = 0.01
    return lam * sum(wi**2 for wi in w)


def p027() -> float:
    # Arc length r * theta for r=7 cm, theta=60 degrees = pi/3 rad.
    r = 7.0
    theta = math.radians(60)
    return r * theta


def p028() -> float:
    # 96 cells in series, 3.2 V each, 100 Ah.
    cells = 96
    cell_v = 3.2
    capacity_ah = 100.0
    return cells * cell_v * capacity_ah / 1000


def p029() -> float:
    # One GD step on f(x)=(x-5)^2 from x0=0, eta=0.2.
    x0, eta, center = 0.0, 0.2, 5.0
    grad = 2 * (x0 - center)
    return x0 - eta * grad


def p030() -> float:
    # f(x)=x ln x => f'(x)=ln x + 1 at x=e.
    x = math.e
    return math.log(x) + 1


def p031() -> float:
    # 60 kWh battery, 20% to 80%, 11 kW charger, 90% efficiency.
    battery_kwh = 60.0
    soc_delta = 0.80 - 0.20
    charger_kw = 11.0
    efficiency = 0.90
    energy_added = battery_kwh * soc_delta
    grid_energy = energy_added / efficiency
    return grid_energy / charger_kw


def p032() -> int:
    # Dense layer 4 inputs -> 3 outputs with bias.
    inputs, outputs = 4, 3
    return inputs * outputs + outputs


def p033() -> float:
    # Sum_{n=0}^inf (1/2)^n = 1/(1-r).
    r = 0.5
    return 1.0 / (1.0 - r)


def p034() -> float:
    # P = eta * rho * g * Q * h, in MW.
    eta = 0.85
    rho = 1000.0
    g = 9.81
    q = 50.0
    h = 20.0
    return eta * rho * g * q * h / 1e6


def p035() -> float:
    # -ln(0.9).
    p_hat = 0.9
    return -math.log(p_hat)


def p036() -> int:
    # lcm(84, 36).
    a, b = 84, 36
    return abs(a * b) // math.gcd(a, b)


def p037() -> float:
    # Betz limit 16/27 as a percentage.
    return 100 * 16 / 27


def p038() -> float:
    # Binary entropy in bits for p=0.9.
    p = 0.9
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def p039() -> float:
    # Bayes rule: prevalence 1%, sensitivity 99%, specificity 99%.
    prevalence = 0.01
    sensitivity = 0.99
    specificity = 0.99
    numerator = sensitivity * prevalence
    false_positive_term = (1 - specificity) * (1 - prevalence)
    return numerator / (numerator + false_positive_term)


def p040() -> float:
    # Wind power 1/2 rho A v^3, diameter 80 m, rho=1.225, v=10 m/s, in MW.
    diameter = 80.0
    radius = diameter / 2
    area = math.pi * radius**2
    rho = 1.225
    v = 10.0
    return 0.5 * rho * area * v**3 / 1e6


def p041() -> float:
    # Cosine similarity of a=[1,2,2] and b=[2,1,0].
    a = [1.0, 2.0, 2.0]
    b = [2.0, 1.0, 0.0]
    dot = sum(ai * bi for ai, bi in zip(a, b))
    norm_a = math.sqrt(sum(ai**2 for ai in a))
    norm_b = math.sqrt(sum(bi**2 for bi in b))
    return dot / (norm_a * norm_b)


def p042() -> float:
    # Volume of sphere radius 3: (4/3) pi r^3 = 36 pi.
    r = 3.0
    return (4 / 3) * math.pi * r**3


def p043() -> float:
    # RL series circuit R=30, X_L=40 across 100 V rms; real power in R.
    r, x_l, v = 30.0, 40.0, 100.0
    z = math.hypot(r, x_l)
    current = v / z
    return current**2 * r


def p044() -> float:
    # w <- w - eta * (g + lambda * w) for w=1, g=0.5, eta=0.1, lambda=0.01.
    w, g, eta, lam = 1.0, 0.5, 0.1, 0.01
    return w - eta * (g + lam * w)


def p045() -> tuple[float, float]:
    # Solve 2x + 3y = 12 and x - y = 1.
    # x = y + 1 => 2(y+1) + 3y = 12 => 5y = 10.
    y = (12 - 2 * 1) / 5
    x = y + 1
    return (x, y)


def p046() -> float:
    # Reserve margin (15 - 12) / 12 as a percentage.
    available_mw = 15.0
    peak_mw = 12.0
    return 100 * (available_mw - peak_mw) / peak_mw


def p047() -> float:
    # Softmax of scores [0, 1, 1]; weight of second position.
    scores = [0.0, 1.0, 1.0]
    exps = [math.exp(s) for s in scores]
    return exps[1] / sum(exps)


def p048() -> float:
    # Minimum of x^2 + 4x + 7 = (x+2)^2 + 3.
    a, b, c = 1.0, 4.0, 7.0
    x_min = -b / (2 * a)
    return a * x_min**2 + b * x_min + c


def p049() -> float:
    # 10 kg H2 at 120 MJ/kg, converted to kWh (1 kWh = 3.6 MJ).
    mass_kg = 10.0
    lhv_mj_per_kg = 120.0
    return mass_kg * lhv_mj_per_kg / 3.6


def p050() -> float:
    # Accuracy from TP=50, TN=40, FP=10, FN=0, in percent.
    tp, tn, fp, fn = 50, 40, 10, 0
    total = tp + tn + fp + fn
    return 100 * (tp + tn) / total


def p051() -> int:
    # 3-person committees from 7 people.
    return math.comb(7, 3)


def p052() -> float:
    # Synchronous speed n = 120 f / p for f=50 Hz, p=4 poles.
    f, poles = 50.0, 4
    return 120 * f / poles


SOLUTIONS = {
    1: p001,
    2: p002,
    3: p003,
    4: p004,
    5: p005,
    6: p006,
    7: p007,
    8: p008,
    9: p009,
    10: p010,
    11: p011,
    12: p012,
    13: p013,
    14: p014,
    15: p015,
    16: p016,
    17: p017,
    18: p018,
    19: p019,
    20: p020,
    21: p021,
    22: p022,
    23: p023,
    24: p024,
    25: p025,
    26: p026,
    27: p027,
    28: p028,
    29: p029,
    30: p030,
    31: p031,
    32: p032,
    33: p033,
    34: p034,
    35: p035,
    36: p036,
    37: p037,
    38: p038,
    39: p039,
    40: p040,
    41: p041,
    42: p042,
    43: p043,
    44: p044,
    45: p045,
    46: p046,
    47: p047,
    48: p048,
    49: p049,
    50: p050,
    51: p051,
    52: p052,
}
