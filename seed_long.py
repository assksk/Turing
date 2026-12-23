"""Independent noise realizations at the reference point (L=10, N=100, h=10/99,
dt=1e-3, T=1600, reflection-ghost zero-flux closure).

Usage: python seed_long.py <seed> [T]
Saves seed_run_<seed>.npz with final fields and history of rms and top DCT mode.
"""
import sys, time, math
import numpy as np
from scipy.fft import dctn

seed = int(sys.argv[1]); T = float(sys.argv[2]) if len(sys.argv) > 2 else 1600.0
k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3, 1.4
N = 100; L = 10.0; h = L / (N - 1); dt = 1e-3
ms, ps = 0.6144078704, 3.330056155
rng = np.random.default_rng(seed)
m = ms + 5e-3 * (2 * rng.random((N, N)) - 1)
p = ps + 5e-3 * (2 * rng.random((N, N)) - 1)
inv = 1.0 / h ** 2
mb = np.empty((N + 2, N + 2)); pb = np.empty((N + 2, N + 2))
kk = math.pi * np.arange(N) / L
KX, KY = np.meshgrid(kk, kk, indexing='ij'); K = np.hypot(KX, KY)
ts, rms, ktop = [], [], []
t0 = time.time(); nt = int(round(T / dt))
for n in range(nt + 1):
    if n % 50000 == 0:
        C = np.abs(dctn(m - m.mean(), type=2, norm='ortho')); C[0, 0] = 0.0
        i, j = np.unravel_index(np.argmax(C), C.shape)
        ts.append(n * dt); rms.append(float(m.std())); ktop.append(float(K[i, j]))
        print(f'seed {seed} t={n*dt:6.0f} rms={rms[-1]:.4f} k_top={ktop[-1]:.3f} ({i},{j}) el={time.time()-t0:.0f}s', flush=True)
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
np.savez(f'seed_run_{seed}.npz', m=m, p=p, ts=np.array(ts), rms=np.array(rms),
         ktop=np.array(ktop), seed=seed, T=T)
print('saved', f'seed_run_{seed}.npz', 'rms', m.std(), 'range', m.min(), m.max())
