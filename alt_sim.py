"""Simulation of the two alternative functional responses and a negative control.

Usage:  python alt_sim.py bd | h3 | h3ref

bd    : Beddington-DeAngelis, c=0.1, k3=0.8, k1=0.4 (above the shifted threshold
        k3c=0.659 at d2=1.4); expected Turing-unstable.
h3    : Holling III, chi=0.8, k3=0.5, k1=1.6 (k1 raised so that A>0); unstable.
h3ref : Holling III, chi=1, k3=0.5, k1=0.4 (reference parameters); no Turing
        instability for any d2; expected to relax to the coexistence state.

L=10, N=101 (h=0.1), dt=1e-3, reflection-ghost zero-flux boundaries,
uniform noise amplitude 5e-3, seed 20261218.
"""
import sys, time, math, json
import numpy as np
from scipy import ndimage

case = sys.argv[1]
L, N = 10.0, 101
h = L / (N - 1)
dt = 1e-3
ms, ps = 0.6144078704, 3.330056155
seed = 20261218

base = dict(k1=0.4, k2=0.6, k3=0.5, k4=0.3, k5=4 / 21, k6=0.3, d1=1e-3, d2=1.4)
if case == 'bd':
    p = dict(base, k3=0.8, c=0.1)
    f = lambda m, p_: m / (1.0 + m + 0.1 * p_)
    T = 800.0
elif case == 'h3':
    p = dict(base, k1=1.6, k3=0.5, chi=0.8)
    f = lambda m, p_: m * m / (m * m + 0.8 ** 2)
    T = 800.0
elif case == 'h3ref':
    p = dict(base, k1=0.4, k3=0.5, chi=1.0)
    f = lambda m, p_: m * m / (m * m + 1.0)
    T = 300.0
else:
    raise SystemExit('unknown case')

# coexistence state (from alt_functional.json)
an = json.load(open('alt_functional.json'))
if case == 'bd':
    mstar, pstar = an['BD_c01_k308']['state']['m'], an['BD_c01_k308']['state']['p']
elif case == 'h3':
    mstar, pstar = an['H3_k16']['state']['m'], an['H3_k16']['state']['p']
else:
    mstar, pstar = an['H3_chi1']['state']['m'], an['H3_chi1']['state']['p']
print(case, 'equilibrium', mstar, pstar)

rng = np.random.default_rng(seed)
m = mstar + 5e-3 * (2 * rng.random((N, N)) - 1)
p_f = pstar + 5e-3 * (2 * rng.random((N, N)) - 1)
inv = 1.0 / h ** 2
mb = np.empty((N + 2, N + 2))
pb = np.empty((N + 2, N + 2))
k1, k2, k3, k4, k5, k6, d1, d2 = p['k1'], p['k2'], p['k3'], p['k4'], p['k5'], p['k6'], p['d1'], p['d2']

ts, rm = [], []
t0 = time.time()
nt = int(round(T / dt))
for n in range(nt + 1):
    if n % 5000 == 0:
        ts.append(n * dt); rm.append(float(m.std()))
        if n % 100000 == 0:
            print(f'{case} t={n*dt:6.1f} rms_m={rm[-1]:.4f} max|m-m*|={np.abs(m-mstar).max():.4f} el={time.time()-t0:.0f}s', flush=True)
    if n == nt:
        break
    mb[1:-1, 1:-1] = m; mb[0, 1:-1] = m[1]; mb[-1, 1:-1] = m[-2]
    mb[1:-1, 0] = m[:, 1]; mb[1:-1, -1] = m[:, -2]
    pb[1:-1, 1:-1] = p_f; pb[0, 1:-1] = p_f[1]; pb[-1, 1:-1] = p_f[-2]
    pb[1:-1, 0] = p_f[:, 1]; pb[1:-1, -1] = p_f[:, -2]
    lm = (mb[2:, 1:-1] + mb[:-2, 1:-1] + mb[1:-1, 2:] + mb[1:-1, :-2] - 4 * m) * inv
    lp = (pb[2:, 1:-1] + pb[:-2, 1:-1] + pb[1:-1, 2:] + pb[1:-1, :-2] - 4 * p_f) * inv
    G = k3 * p_f * f(m, p_f)
    m = m + dt * (d1 * lm + k1 * m + m * (1 - k2 * m) - G)
    p_f = p_f + dt * (d2 * lp + k4 * p_f * (1 - k5 * p_f) + G - k6 * p_f)

# diagnostics
F = np.fft.fft2(m - m.mean()); amp = np.abs(F) / m.size
amp[0, 0] = 0.0
kx = np.fft.fftfreq(N, d=h) * 2 * math.pi
KX, KY = np.meshgrid(kx, kx, indexing='ij'); K = np.sqrt(KX ** 2 + KY ** 2)
i, j = np.unravel_index(np.argmax(amp), amp.shape)
k_top = float(K[i, j])
thr = 0.5 * (m.min() + m.max()); low = m < thr
lab, nc = ndimage.label(low)
sizes = ndimage.sum(low, lab, range(1, nc + 1)) if nc else np.array([])
print(f'final: rms_m={m.std():.4f} range [{m.min():.4f},{m.max():.4f}] k_top={k_top:.3f} Lam={2*math.pi/k_top:.3f} '
      f'n_low={nc} low_fraction={low.mean():.3f} rms_p={p_f.std():.4f}')
np.savez(f'alt_{case}.npz', m=m, p=p_f, ts=np.array(ts), rms_m=np.array(rm), k_top=k_top,
         mstar=mstar, pstar=pstar, T=T, dt=dt, h=h, case=case)
print('saved', f'alt_{case}.npz')
