"""Fixed-h domain-size scan for the modal-count test.

L in {5,10,15,20}, h=0.1 (so N = L/h + 1 = 51, 101, 151, 201), dt = 1.5e-3,
T = 1200, zero-flux boundary by reflection ghosts (second-order closure).
Same uniform-noise initial data (seed 20261218) on each grid.  Saves the final
fields and the RMS time series for offline analysis.
"""
import numpy as np, sys, time

L = float(sys.argv[1])
k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3, 1.4
ms, ps = 0.6144078704, 3.330056155
h = 0.1
N = int(round(L / h)) + 1
dt = 1.5e-3
T = 1200.0
nt = int(round(T / dt))
sample = 5.0

rng = np.random.default_rng(20261218)
m = ms + 5e-3 * (2 * rng.random((N, N)) - 1)
p = ps + 5e-3 * (2 * rng.random((N, N)) - 1)
inv = 1.0 / h ** 2
mb = np.empty((N + 2, N + 2))
pb = np.empty((N + 2, N + 2))

ts, rm, rp = [], [], []
t0 = time.time()
every = int(round(sample / dt))
for n in range(nt + 1):
    if n % every == 0:
        ts.append(n * dt)
        rm.append(float(m.std()))
        rp.append(float(p.std()))
        if n % (every * 20) == 0:
            print(f'L={L:g} t={n*dt:7.1f} rms_m={rm[-1]:.4f} rms_p={rp[-1]:.4f} elapsed={time.time()-t0:6.1f}s', flush=True)
    if n == nt:
        break
    mb[1:-1, 1:-1] = m; mb[0, 1:-1] = m[1]; mb[-1, 1:-1] = m[-2]
    mb[1:-1, 0] = m[:, 1]; mb[1:-1, -1] = m[:, -2]
    pb[1:-1, 1:-1] = p; pb[0, 1:-1] = p[1]; pb[-1, 1:-1] = p[-2]
    pb[1:-1, 0] = p[:, 1]; pb[1:-1, -1] = p[:, -2]
    lm = (mb[2:, 1:-1] + mb[:-2, 1:-1] + mb[1:-1, 2:] + mb[1:-1, :-2] - 4 * m) * inv
    lp = (pb[2:, 1:-1] + pb[:-2, 1:-1] + pb[1:-1, 2:] + pb[1:-1, :-2] - 4 * p) * inv
    G = k3 * m * p / (m + 1.0)
    m = m + dt * (d1 * lm + (k1 + 1.0) * m - k2 * m * m - G)
    p = p + dt * (d2 * lp + k4 * p - k4 * k5 * p * p + G - k6 * p)

tag = f'L{int(L)}'
np.savez(f'domain_{tag}.npz', m=m, p=p, ts=np.array(ts), rms_m=np.array(rm), rms_p=np.array(rp),
         N=N, h=h, dt=dt, T=T, L=L, seed=20261218)
print('saved', tag, 'range m', float(m.min()), float(m.max()), 'p', float(p.min()), float(p.max()))
