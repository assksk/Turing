"""Clean check of the linear growth rate.

Initialise the fully nonlinear finite-difference scheme with a small multiple of the
discrete fastest-eigenvector (5-point Neumann Laplacian, mode (4,9), amplitude 1e-4)
and fit the modal amplitude of the m-component on a late window.  The discrete linear
eigenvalue for this mode is compared with the fitted rate.
"""
import numpy as np, time, json

k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 0.001, 1.4
ms, ps = 0.6144078704, 3.330056155

A = -k2 * ms + k3 * ps * ms / (ms + 1) ** 2
B = -k3 * ms / (ms + 1)
C = k3 * ps / (ms + 1) ** 2
D0 = k4 - 2 * k4 * k5 * ps + k3 * ms / (ms + 1) - k6

N = 100
L = 10.0
h = L / (N - 1)
dt = 1e-3

nx, ny = 4, 9
mu = (4 / h**2) * (np.sin(nx * np.pi / (2 * (N - 1))) ** 2 + np.sin(ny * np.pi / (2 * (N - 1))) ** 2)
M = np.array([[A - d1 * mu, B], [C, D0 - d2 * mu]])
ev, V = np.linalg.eig(M)
i = np.argmax(ev.real)
lam_disc, vec = ev[i].real, V[:, i].real
vec = vec / vec[np.argmax(np.abs(vec))]

ii = np.arange(N)
phi = np.cos(nx * np.pi * ii / (N - 1))[:, None] * np.cos(ny * np.pi * ii / (N - 1))[None, :]
norm = (phi ** 2).sum()

amp0 = 1e-4
m = ms + amp0 * vec[0] * phi
p = ps + amp0 * vec[1] * phi

def lap(u):
    up = np.pad(u, 1, mode='edge')
    return (up[2:, 1:-1] + up[:-2, 1:-1] + up[1:-1, 2:] + up[1:-1, :-2] - 4 * u) / h**2

T = 600.0
nt = int(round(T / dt))
sample = 50  # every 0.05 time units
ts, am, ap = [], [], []
t0 = time.time()
for n in range(nt + 1):
    if n % sample == 0:
        ts.append(n * dt)
        am.append(((m - ms) * phi).sum() / norm)
        ap.append(((p - ps) * phi).sum() / norm)
        if n % 200000 == 0:
            print('t=', round(n * dt, 1), 'amp=', am[-1], 'elapsed', round(time.time() - t0, 1), flush=True)
    if n == nt:
        break
    dm = d1 * lap(m) + k1 * m + m * (1 - k2 * m) - k3 * m * p / (m + 1)
    dp = d2 * lap(p) + k4 * p * (1 - k5 * p) + k3 * m * p / (m + 1) - k6 * p
    m = m + dt * dm
    p = p + dt * dp

ts = np.array(ts)
am = np.array(am)
ap = np.array(ap)

def fit(y, t0w, t1w):
    mask = (ts >= t0w) & (ts <= t1w)
    slope, intercept = np.polyfit(ts[mask], np.log(y[mask] * np.sign(y[mask])), 1)
    r2 = np.corrcoef(ts[mask], np.log(np.abs(y[mask])))[0, 1] ** 2
    return slope, r2

res = {}
for (a, b) in [(50, 300), (100, 500), (200, 580)]:
    sm, r2m = fit(am, a, b)
    sp, r2p = fit(ap, a, b)
    res[f'window_{a}_{b}'] = {'lambda_m': sm, 'r2_m': r2m, 'lambda_p': sp, 'r2_p': r2p}
res['lambda_discrete'] = lam_disc
res['eigenvector'] = vec.tolist()
res['mu'] = mu
print(json.dumps(res, indent=1))
json.dump(res, open('validate_growth.json', 'w'), indent=1)
