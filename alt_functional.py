"""Alternative functional responses: equilibria, kinetic stability, Turing region.

Three grazing responses, all written as intake per capita k3 * f(m, p):
  H2    f = m / (m + 1)                  (baseline, Holling type II)
  H3    f = m^2 / (m^2 + chi^2)          (Holling type III, half-saturation chi)
  BD    f = m / (1 + m + c p)            (Beddington-DeAngelis, interference c)

For each response the coexistence equilibrium is continued, its Jacobian
(A, B, C, D0) assembled, the kinetics checked, the instability interval in d2
located (Delta(q) < 0 for some q), and the critical grazing strength k3c at
d2 = 1.4 found by bisection.  Writes alt_functional.json.
"""
import json, math
import numpy as np
from scipy.optimize import fsolve, brentq

K2, K4, K5, K6, D1 = 0.6, 0.3, 4.0 / 21.0, 0.3, 1e-3
QS = np.logspace(-3, 3, 60000)


def f_h2(m, p):
    return m / (m + 1.0)


def make_h3(chi):
    return lambda m, p: m * m / (m * m + chi * chi)


def make_bd(c):
    return lambda m, p: m / (1.0 + m + c * p)


def equilibria(f, k1, k3):
    out = []
    for m0 in np.linspace(0.02, 3.0, 13):
        for p0 in (0.3, 1.5, 3.0, 5.0, 7.0):
            s, info, ier, msg = fsolve(
                lambda v: [k1 * v[0] + v[0] * (1 - K2 * v[0]) - k3 * v[1] * f(*v),
                           K4 * v[1] * (1 - K5 * v[1]) + k3 * v[1] * f(*v) - K6 * v[1]],
                [m0, p0], full_output=True)
            if ier == 1 and s[0] > 1e-6 and s[1] > 1e-6 and \
                    not any(np.allclose(s, x, atol=1e-6) for x in out):
                out.append(s)
    return out


def jacobian(f, k1, k3, ms, ps, eps=1e-6):
    G = lambda m, p: k3 * p * f(m, p)
    Gm = (G(ms + eps, ps) - G(ms - eps, ps)) / (2 * eps)
    Gp = (G(ms, ps + eps) - G(ms, ps - eps)) / (2 * eps)
    A = k1 + 1 - 2 * K2 * ms - Gm
    B = -Gp
    C = Gm
    D0 = K4 - 2 * K4 * K5 * ps + Gp - K6
    return A, B, C, D0


def dispersion(A, B, C, D0, d2):
    det = A * D0 - B * C
    tr = A + D0
    Delta = D1 * d2 * QS ** 2 - (d2 * A + D1 * D0) * QS + det
    tau = (D1 + d2) * QS - tr
    disc = tau ** 2 - 4 * Delta
    lam = np.where(disc >= 0, (-tau + np.sqrt(np.maximum(disc, 0))) / 2, -1e9)
    i = int(np.argmax(lam))
    return dict(minDelta=float(Delta.min()), lam=float(lam[i]),
                k=float(math.sqrt(QS[i])), Lam=float(2 * math.pi / math.sqrt(QS[i])))


def d2_onset(A, B, C, D0, d2max=1e5):
    """Smallest d2 with Delta(q) < 0 for some q, or None."""
    g = lambda d2: dispersion(A, B, C, D0, d2)['minDelta']
    logs = np.linspace(-2, math.log10(d2max), 160)
    vals = [g(10 ** x) for x in logs]
    for i in range(1, len(logs)):
        if vals[i - 1] > 0 > vals[i]:
            return brentq(g, 10 ** logs[i - 1], 10 ** logs[i])
    return None


def state(f, k1, k3):
    """Kinetically stable coexistence state (unique in the tested region)."""
    for ms, ps in equilibria(f, k1, k3):
        A, B, C, D0 = jacobian(f, k1, k3, ms, ps)
        if A + D0 < 0 and A * D0 - B * C > 0:
            return dict(m=float(ms), p=float(ps), A=A, B=B, C=C, D0=D0,
                        tr=A + D0, det=A * D0 - B * C)
    return None


def k3_crit(f, k1, d2=1.4, k3lo=0.05, k3hi=2.0, n=80):
    """Critical grazing strength at d2: first k3 with min_q Delta < 0."""
    g = lambda k3: (lambda s: dispersion(s['A'], s['B'], s['C'], s['D0'], d2)['minDelta']
                    if s is not None else None)(state(f, k1, k3))
    ks = np.linspace(k3lo, k3hi, n)
    vals = [g(k) for k in ks]
    for i in range(1, n):
        if vals[i - 1] is not None and vals[i] is not None and vals[i - 1] > 0 > vals[i]:
            return brentq(g, ks[i - 1], ks[i])
    return None


out = {}

# ---------------------------------------------------------------- baseline H2
f = f_h2
s = state(f, 0.4, 0.5)
d2c = d2_onset(s['A'], s['B'], s['C'], s['D0'])
k3c_val = k3_crit(f, 0.4)
d = dispersion(s['A'], s['B'], s['C'], s['D0'], 1.4)
out['H2'] = dict(state=s, d2c=d2c, k3c=k3c_val, at14=d)
print(f"H2  k3=0.5: m*={s['m']:.5f} p*={s['p']:.5f} A={s['A']:+.5f} D0={s['D0']:+.5f} "
      f"d2c={d2c:.4f} k3c={k3c_val:.5f} lam(max)={d['lam']:.4e} kmax={d['k']:.4f}")

# --------------------------------------------------- Holling III, chi = 1
f3 = make_h3(1.0)
Avals = {}
for k3 in np.linspace(0.05, 2.0, 40):
    s = state(f3, 0.4, k3)
    Avals[round(float(k3), 3)] = None if s is None else float(s['A'])
Amax = max(v for v in Avals.values() if v is not None)
s3 = state(f3, 0.4, 0.5)
out['H3_chi1'] = dict(state=s3, A_max_over_k3=Amax, A_table=Avals)
print(f"H3(chi=1,k1=0.4) k3=0.5: m*={s3['m']:.4f} p*={s3['p']:.4f} A={s3['A']:+.4f} "
      f"D0={s3['D0']:+.4f}  max A over k3 in [0.05,2] = {Amax:+.4f}")

# ------------------------------------------- Holling III with stronger growth
f3b = make_h3(0.8)
k1b = 1.6
s3b = state(f3b, k1b, 0.5)
d2c3 = d2_onset(s3b['A'], s3b['B'], s3b['C'], s3b['D0'])
d3b = dispersion(s3b['A'], s3b['B'], s3b['C'], s3b['D0'], 1.4)
out['H3_k16'] = dict(state=s3b, d2c=d2c3, at14=d3b)
print(f"H3(chi=0.8,k1=1.6) k3=0.5: m*={s3b['m']:.4f} p*={s3b['p']:.4f} A={s3b['A']:+.4f} "
      f"D0={s3b['D0']:+.4f} d2c={d2c3:.4f} lam={d3b['lam']:.4e} kmax={d3b['k']:.3f}")

# --------------------------------------------------------- Beddington-DeAngelis
bd = {}
for c in [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3]:
    f = make_bd(c)
    s = state(f, 0.4, 0.5)
    rec = dict(c=c, m=s['m'], p=s['p'], A=s['A'], D0=s['D0'], tr=s['tr'], det=s['det'])
    rec['d2c'] = d2_onset(s['A'], s['B'], s['C'], s['D0']) if s['A'] > 0 else None
    rec['k3c'] = k3_crit(f, 0.4)
    bd[str(c)] = rec
    print(f"BD c={c:<5}: m*={s['m']:.4f} p*={s['p']:.4f} A={s['A']:+.4f} D0={s['D0']:+.4f} "
          f"d2c(k3=.5)={rec['d2c']} k3c(d2=1.4)={rec['k3c']}")

f = make_bd(0.1)
sb = state(f, 0.4, 0.8)
db = dispersion(sb['A'], sb['B'], sb['C'], sb['D0'], 1.4)
out['BD_c01_k308'] = dict(state=sb, at14=db)
print(f"BD(c=0.1,k3=0.8): m*={sb['m']:.4f} p*={sb['p']:.4f} A={sb['A']:+.4f} D0={sb['D0']:+.4f} "
      f"lam={db['lam']:.4e} kmax={db['k']:.4f} Lam={db['Lam']:.4f}")
out['BD_sweep'] = bd

json.dump(out, open('alt_functional.json', 'w'), indent=1)
print('written alt_functional.json')
