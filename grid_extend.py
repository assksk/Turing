"""Continue a saved gridsat_h*.npz run to a longer final time.

Usage: python grid_extend.py <h> <Tend>
Deterministic restart from the saved final field; appends to the stored
rms history (5-time-unit sampling) and overwrites the npz with T = Tend.
"""
import sys, time
import numpy as np

L = 5.0
h = float(sys.argv[1]); Tend = float(sys.argv[2])
tag = f'h{h}'.replace('.', 'p')
d = np.load(f'gridsat_{tag}.npz')
m, p = d['m'].copy(), d['p'].copy()
ts, rm, rp = list(d['ts']), list(d['rms_m']), list(d['rms_p'])
t_cur = float(d['T']); N = int(d['N']); dt = float(d['dt'])
h = L / (N - 1)
k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3, 1.4
inv = 1.0 / h ** 2
mb = np.empty((N + 2, N + 2)); pb = np.empty((N + 2, N + 2))
nt = int(round((Tend - t_cur) / dt))
every = max(1, int(round(5.0 / dt)))
t0 = time.time()
for n in range(nt + 1):
    if n % every == 0 and n > 0:
        ts.append(t_cur + n * dt); rm.append(float(m.std())); rp.append(float(p.std()))
        if n % (every * 40) == 0:
            print(f'h={h:g} t={t_cur+n*dt:7.1f} rms_m={rm[-1]:.4f} elapsed={time.time()-t0:6.1f}s', flush=True)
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

np.savez(f'gridsat_{tag}.npz', m=m, p=p, ts=np.array(ts), rms_m=np.array(rm),
         rms_p=np.array(rp), L=L, h=h, dt=dt, T=Tend, N=N, seed=20261218)
print(f'extended gridsat_{tag}.npz to T={Tend}  m range {m.min():.4f} {m.max():.4f}  rms {m.std():.5f}')
