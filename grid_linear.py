"""Spatial convergence of the five-point discrete dispersion relation.

(1) Symbol test: for h = 0.2 ... 0.0125 the largest growth rate of the
    linearised semi-discrete scheme is computed over the continuous wavevector
    (k_x h, k_y h in [0, pi]),
        mu_h(k) = (4/h^2)[sin^2(kx h/2) + sin^2(ky h/2)],
    and compared with the continuous maximum (k_max, lambda_max).
(2) Fixed-mode test on (0,10)^2: the growth rate of the discrete mode (4,9),
    k = pi*sqrt(97)/10 = 3.09411, is compared with the continuous growth rate
    at that wavenumber for h = 0.2, 0.1, 0.05, 0.025, 0.0125.
Writes grid_linear.json.
"""
import json, math
import numpy as np
from scipy.optimize import minimize, minimize_scalar

k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3, 1.4
ms, ps = 0.6144078704, 3.330056155
A = -k2 * ms + k3 * ps * ms / (ms + 1) ** 2
B = -k3 * ms / (ms + 1)
C = k3 * ps / (ms + 1) ** 2
D0 = k4 - 2 * k4 * k5 * ps + k3 * ms / (ms + 1) - k6
tr, det = A + D0, A * D0 - B * C

def lam_cont_q(q):
    tau = (d1 + d2) * q - tr
    Delta = d1 * d2 * q * q - (d2 * A + d1 * D0) * q + det
    disc = tau * tau - 4 * Delta
    return (-tau + np.sqrt(np.maximum(disc, 0))) / 2

r = minimize_scalar(lambda k: -float(lam_cont_q(k * k)), bounds=(1.0, 6.0),
                    method='bounded', options=dict(xatol=1e-13))
kmax0, lam0 = float(r.x), float(-r.fun)

def symbol_lam(h, kx, ky):
    q = (4 / h ** 2) * (np.sin(kx * h / 2) ** 2 + np.sin(ky * h / 2) ** 2)
    return float(lam_cont_q(q))

def discrete_max(h):
    ks = np.linspace(0.0, math.pi / h, 121)
    best = (-1e9, 0.0, 0.0)
    for kx in ks:
        for ky in ks:
            l = symbol_lam(h, kx, ky)
            if l > best[0]:
                best = (l, kx, ky)
    res = minimize(lambda x: -symbol_lam(h, x[0], x[1]), [best[1], best[2]],
                   method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-18, maxiter=4000))
    kx, ky = res.x
    return math.hypot(kx, ky), float(-res.fun)

rows = []
for h in [0.2, 0.1, 0.05, 0.025, 0.0125]:
    kh, lh = discrete_max(h)
    # growth rate of the symbol at the continuous maximiser, direction (1,1)
    ka = kmax0 / math.sqrt(2.0)
    l_at_k0 = symbol_lam(h, ka, ka)
    rows.append(dict(h=h, k=kh, lam=lh, e_k=abs(kh - kmax0) / kmax0,
                     lam_k0=l_at_k0, e_lam=abs(l_at_k0 - lam0) / lam0))
print(f"continuous: k_max={kmax0:.8f} lambda_max={lam0:.10e}")
for r_ in rows:
    print(f"h={r_['h']:<7} k_h={r_['k']:.8f} lam_h={r_['lam']:.10e} |dk|/k={r_['e_k']:.3e} "
          f"lam_h(k0)={r_['lam_k0']:.10e} |dlam|/lam={r_['e_lam']:.3e}")
for i in range(len(rows) - 1):
    r1, r2 = rows[i], rows[i + 1]
    print(f"  order k {math.log2(r1['e_k'] / r2['e_k']):.2f}  lam {math.log2(r1['e_lam'] / r2['e_lam']):.2f}")

# fixed discrete mode (4,9) on L=10
L = 10.0
kx, ky = 4 * math.pi / L, 9 * math.pi / L
q_c = kx * kx + ky * ky
lam_mode_cont = float(lam_cont_q(q_c))
mode = []
for N in [51, 101, 201, 401, 801]:
    h = L / (N - 1)
    mu = -(4 / h ** 2) * (math.sin(kx * h / 2) ** 2 + math.sin(ky * h / 2) ** 2)
    lh = float(lam_cont_q(-mu))
    mode.append(dict(N=N, h=h, lam=lh, e=abs(lh - lam_mode_cont)))
    print(f"mode(4,9) N={N:4d} h={h:.4f}: lam_h={lh:.10e} cont={lam_mode_cont:.10e} "
          f"abs err={abs(lh-lam_mode_cont):.3e}")
for i in range(len(mode) - 1):
    print(f"  order {math.log2(mode[i]['e'] / mode[i + 1]['e']):.2f}")

json.dump(dict(continuous=dict(k=kmax0, lam=lam0, k_mode49=math.sqrt(q_c),
                               lam_mode49=lam_mode_cont),
               symbol=rows, mode49=mode), open('grid_linear.json', 'w'), indent=1)
print('written grid_linear.json')
