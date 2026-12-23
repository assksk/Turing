"""Neumann-cosine diagnostics of the replication runs (Section 5.6).

Runs analysed (all L=10, N=100, h=10/99, dt=1e-3):
  base   : seed 20261218, copy-ghost closure, d2=1.4, T=2000  (sim_final_base_*.npy)
  base_r : seed 20261218, reflecting closure, d2=1.4, T=2000  (repl_base2.npz)
  seed1  : seed 1, reflecting closure, d2=1.4, T=1600        (seed_run_1.npz)
  seed2  : seed 2, reflecting closure, d2=1.4, T=1600        (seed_run_2.npz)
  d23    : seed 20261218, copy-ghost closure, d2=2.3, T=2000  (sim_final_d23_*.npy)
Writes repl_analysis.json.
"""
import json, math
import numpy as np
from scipy import ndimage
from scipy.fft import dctn

L = 10.0; N = 100
kk = math.pi * np.arange(N) / L
KX, KY = np.meshgrid(kk, kk, indexing='ij'); K = np.hypot(KX, KY)

def stats(m, p, band):
    C = np.abs(dctn(m - m.mean(), type=2, norm='ortho')); C[0, 0] = 0.0
    top = np.argsort(C.ravel())[::-1][:6]
    modes = [[int(t // N), int(t % N), float(K.ravel()[t]), float(C.ravel()[t])] for t in top]
    thr = 0.5 * (m.min() + m.max()); low = m < thr
    lab, nc = ndimage.label(low)
    sizes = ndimage.sum(low, lab, range(1, nc + 1)) if nc else np.array([])
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    inter = [sizes[c - 1] for c in range(1, nc + 1) if c not in border]
    bd = [sizes[c - 1] for c in range(1, nc + 1) if c in border]
    est = len(inter) + sum(bd) / np.mean(inter) if inter else float(len(bd))
    E = C ** 2
    share = float(E[(K >= band[0]) & (K <= band[1])].sum() / E.sum())
    hexc = 3.0 * modes[0][2] ** 2 * L * L / (8 * math.sqrt(3) * math.pi ** 2)
    return dict(rms=float(m.std()), rms_min=float(m.min()), rms_max=float(m.max()),
                amp=float(m.max() - m.mean()), p_rms=float(p.std()),
                p_cv=float(p.std() / p.mean()), gaps_int=len(inter), gaps_bd=len(bd),
                gaps_est=float(est), k_top=modes[0][2], modes=modes,
                k_top_index=[modes[0][0], modes[0][1]], band=list(band),
                band_share=share, hex_at_ktop=float(hexc))

b14 = (2.0744, 4.4079); b23 = (1.5420, 4.6270)   # k_- and k_+ at d2=1.4 and 2.3
rows = {}
rows['base'] = stats(np.load('sim_final_base_m.npy'), np.load('sim_final_base_p.npy'), b14)
d = np.load('repl_base2.npz'); rows['base_r'] = stats(d['m'], d['p'], b14)
for sd in (1, 2):
    d = np.load(f'seed_run_{sd}.npz'); rows[f'seed{sd}'] = stats(d['m'], d['p'], b14)
    rows[f'seed{sd}']['T'] = float(d['T'])
rows['base']['T'] = 2000.0; rows['base_r']['T'] = 2000.0
rows['d23'] = stats(np.load('sim_final_d23_m.npy'), np.load('sim_final_d23_p.npy'), b23)
rows['d23']['T'] = 2000.0
rows['d23_linear'] = dict(k_star=2.6798, band=[1.5420, 4.6270])
rows['d14_linear'] = dict(k_star=3.0296, band=[2.0739, 4.4079])
# pointwise difference between the two closures (same seed, same grid)
mb = np.load('sim_final_base_m.npy'); mr = np.load('repl_base2.npz')['m']
rows['closure_field_diff'] = float(np.sqrt(np.mean((mb - mr) ** 2)))
for k, v in rows.items():
    if isinstance(v, dict) and 'rms' in v:
        print(k, 'rms %.4f range %.4f p_cv %.4f gaps %d/%d est %.1f k_top %.3f %s share %.3f hex %.1f'
              % (v['rms'], v['rms_max'] - v['rms_min'], v['p_cv'], v['gaps_int'], v['gaps_bd'],
                 v['gaps_est'], v['k_top'], v['k_top_index'], v['band_share'], v['hex_at_ktop']))
print('closure field diff rms', rows['closure_field_diff'])
json.dump(rows, open('repl_analysis.json', 'w'), indent=1)
print('written repl_analysis.json')
