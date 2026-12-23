"""Nonlinear convergence study with a smooth initial datum (no noise).

Spatial study: L=5, Gaussian bump about (m*, p*), T=8, dt=1e-4 fixed for all
meshes h=0.2, 0.1, 0.05, 0.025 (N=26, 51, 101, 201); the coarse grid nodes are
a subset of the fine nodes (every second point), so solutions are compared on
common nodes.  With dt fixed the leading temporal error cancels in differences
of successive meshes, so the observed order is the spatial order.
Temporal study: h=0.05 fixed (N=101), dt=1e-4, 2e-4, 4e-4, 8e-4, same T.
Writes grid_smooth.json.
"""
import json, math, time
import numpy as np

k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3, 1.4
ms, ps = 0.6144078704, 3.330056155


def run(L, N, dt, T):
    h = L / (N - 1)
    x = np.linspace(0.0, L, N)
    X, Y = np.meshgrid(x, x, indexing='ij')
    g = 0.15 * np.exp(-((X - L / 2) ** 2 + (Y - L / 2) ** 2) / 0.8)
    m = ms + g
    p = ps + 0.5 * g
    inv = 1.0 / h ** 2
    mb = np.empty((N + 2, N + 2))
    pb = np.empty((N + 2, N + 2))
    nsteps = int(round(T / dt))
    for n in range(nsteps):
        mb[1:-1, 1:-1] = m; mb[0, 1:-1] = m[1]; mb[-1, 1:-1] = m[-2]
        mb[1:-1, 0] = m[:, 1]; mb[1:-1, -1] = m[:, -2]
        pb[1:-1, 1:-1] = p; pb[0, 1:-1] = p[1]; pb[-1, 1:-1] = p[-2]
        pb[1:-1, 0] = p[:, 1]; pb[1:-1, -1] = p[:, -2]
        lm = (mb[2:, 1:-1] + mb[:-2, 1:-1] + mb[1:-1, 2:] + mb[1:-1, :-2] - 4.0 * m) * inv
        lp = (pb[2:, 1:-1] + pb[:-2, 1:-1] + pb[1:-1, 2:] + pb[1:-1, :-2] - 4.0 * p) * inv
        G = k3 * m * p / (m + 1.0)
        m = m + dt * (d1 * lm + (k1 + 1.0) * m - k2 * m * m - G)
        p = p + dt * (d2 * lp + k4 * p - k4 * k5 * p * p + G - k6 * p)
    return m, p


def rms(a, b):
    return float(np.sqrt(np.mean((a - b) ** 2)))


out = {}
print('--- spatial study, L=5, T=8, dt=1e-4')
sp, vals = [], {}
for N in (26, 51, 101, 201):
    t0 = time.time()
    m, p = run(5.0, N, 1e-4, 8.0)
    vals[N] = (m, p)
    sp.append(dict(N=N, h=5.0 / (N - 1)))
    print(f'  N={N:4d} h={5.0/(N-1):.4f} time={time.time()-t0:.1f}s max|m-m*|={np.abs(m-ms).max():.5e}')
for i in range(len(sp) - 1):
    N, N2 = sp[i]['N'], sp[i + 1]['N']
    mc, pc = vals[N]; mf, pf = vals[N2]
    sp[i]['rms_m'] = rms(mf[::2, ::2], mc)
    sp[i]['rms_p'] = rms(pf[::2, ::2], pc)
for i in range(len(sp) - 2):
    sp[i]['order_m'] = math.log2(sp[i]['rms_m'] / sp[i + 1]['rms_m'])
    sp[i]['order_p'] = math.log2(sp[i]['rms_p'] / sp[i + 1]['rms_p'])
    print(f"  N={sp[i]['N']}->{sp[i+1]['N']}: rms_m={sp[i]['rms_m']:.3e} order={sp[i]['order_m']:.2f} | "
          f"rms_p={sp[i]['rms_p']:.3e} order={sp[i]['order_p']:.2f}")
out['spatial'] = sp

print('--- temporal study, L=5, N=101 (h=0.05), T=8')
tm, tv = [], {}
for dt in (4e-4, 2e-4, 1e-4, 5e-5):
    t0 = time.time()
    m, p = run(5.0, 101, dt, 8.0)
    tv[dt] = (m, p)
    tm.append(dict(dt=dt, cfl=dt / ((5.0 / 100) ** 2 / (4 * d2))))
    print(f'  dt={dt:.1e} cfl={tm[-1]["cfl"]:.3f} time={time.time()-t0:.1f}s')
for i in range(len(tm) - 1):
    a, b = tv[tm[i]['dt']], tv[tm[i + 1]['dt']]
    tm[i]['rms'] = max(rms(a[0], b[0]), rms(a[1], b[1]))
for i in range(len(tm) - 2):
    tm[i]['order'] = math.log2(tm[i]['rms'] / tm[i + 1]['rms'])
    print(f"  dt {tm[i]['dt']:.1e}->{tm[i+1]['dt']:.1e}: diff={tm[i]['rms']:.3e} order={tm[i]['order']:.2f}")
out['temporal'] = tm

json.dump(out, open('grid_smooth.json', 'w'), indent=1, default=str)
print('written grid_smooth.json')
