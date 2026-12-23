import numpy as np, time, json

# baseline dimensionless parameters
k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4/21, 0.3, 0.001, 1.4
N = 100
L = 10.0
h = L / (N - 1)
dt = 1e-3
T = 150.0
nt = int(round(T / dt))

def lap(u):
    up = np.pad(u, 1, mode='edge')
    return (up[2:, 1:-1] + up[:-2, 1:-1] + up[1:-1, 2:] + up[1:-1, :-2] - 4 * u) / h**2

rng = np.random.default_rng(20261218)
m = 0.6144078704 + 5e-3 * (2 * rng.random((N, N)) - 1)
p = 3.330056155 + 5e-3 * (2 * rng.random((N, N)) - 1)

modes = [(4, 9), (9, 4), (3, 9), (7, 6), (1, 10), (7, 3)]
series = {f'{a},{b}': {'m': [], 'p': []} for a, b in modes}
ts = []

t0 = time.time()
for n in range(nt + 1):
    if n % 5000 == 0:
        ts.append(n * dt)
        Fm = np.fft.rfft2(m - m.mean())
        Fp = np.fft.rfft2(p - p.mean())
        for a, b in modes:
            # rfft2 index: ky=a, kx=b  (b<N/2)
            series[f'{a},{b}']['m'].append(abs(Fm[a, b]))
            series[f'{a},{b}']['p'].append(abs(Fp[a, b]))
        if n % 20000 == 0:
            print(f't={n*dt:1f} elapsed={time.time()-t0:1f}s mrange={m.max()-m.min():.4f}', flush=True)
    dm = d1 * lap(m) + k1 * m + m * (1 - k2 * m) - k3 * m * p / (m + 1)
    dp = d2 * lap(p) + k4 * p * (1 - k5 * p) + k3 * m * p / (m + 1) - k6 * p
    m = m + dt * dm
    p = p + dt * dp

out = {'ts': ts, 'series': series, 'dt': dt, 'N': N, 'h': h, 'seed': 20261218}
json.dump(out, open('sim_modal_series.json', 'w'))
np.save('sim_final_m.npy', m)
np.save('sim_final_p.npy', p)

# fit growth rates on [20,100]
ts = np.array(ts)
res = {}
for key in series:
    for sp in ('m', 'p'):
        y = np.log(np.array(series[key][sp]) + 1e-300)
        mask = (ts >= 20) & (ts <= 100)
        A = np.polyfit(ts[mask], y[mask], 1)
        res[f'{key}_{sp}'] = (A[0], np.corrcoef(ts[mask], y[mask])[0, 1]**2)
print(json.dumps(res, indent=1))
print('final mean/std m, p:', m.mean(), m.std(), p.mean(), p.std())
