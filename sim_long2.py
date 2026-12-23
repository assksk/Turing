"""Long-time replication run (Section 5.6) with the reflection-ghost closure.

Usage: python sim_long2.py <d2> <tag>
N=100 nodes on (0,10)^2 (h=10/99), dt=1e-3, T=2000, uniform noise +-5e-3 about
(m*, p*) with seed 20261218, zero-flux boundary by reflection ghosts.  Saves
final fields and a time series of rms amplitude and FFT-peak wavenumber.
"""
import sys, time, math, json
import numpy as np

d2 = float(sys.argv[1]); tag = sys.argv[2]
k1, k2, k3, k4, k5, k56, d1 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3
k6 = k56
N = 100; L = 10.0; h = L / (N - 1); dt = 1e-3; T = 2000.0
ms, ps = 0.6144078704, 3.330056155
rng = np.random.default_rng(20261218)
m = ms + 5e-3 * (2 * rng.random((N, N)) - 1)
p = ps + 5e-3 * (2 * rng.random((N, N)) - 1)
inv = 1.0 / h ** 2
mb = np.empty((N + 2, N + 2)); pb = np.empty((N + 2, N + 2))
kx = np.fft.fftfreq(N, d=h) * 2 * math.pi
KX, KY = np.meshgrid(kx, kx, indexing='ij'); K = np.sqrt(KX ** 2 + KY ** 2)
ts, rmv, kpk, amp, prange = [], [], [], [], []
t0 = time.time(); nt = int(round(T / dt))
for n in range(nt + 1):
    if n % 50000 == 0:
        F = np.abs(np.fft.fft2(m - m.mean()))
        F[K < 0.5] = 0.0
        i, j = np.unravel_index(np.argmax(F), F.shape)
        ts.append(n * dt); rmv.append(float(m.std())); kpk.append(float(K[i, j]))
        amp.append(float(m.max() - m.mean())); prange.append(float((p.max() - p.min()) / p.mean()))
        print(f'{tag} t={n*dt:6.0f} rms={rmv[-1]:.4f} kpk={kpk[-1]:.3f} max-mean={amp[-1]:.3f} '
              f'p_rel_range={prange[-1]:.4f} el={time.time()-t0:.0f}s', flush=True)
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
np.savez(f'repl_{tag}.npz', m=m, p=p, ts=np.array(ts), rms=np.array(rmv), kpk=np.array(kpk),
         amp=np.array(amp), prange=np.array(prange), d2=d2)
print('saved', f'repl_{tag}.npz', 'm range', m.min(), m.max(), 'p range', p.min(), p.max())
