"""Analysis of the alternative-functional-response runs (alt_bd, alt_h3, alt_h3ref).

Neumann cosine spectrum (DCT-II) of the terminal algal field, linear band and
fastest wavenumber at the same parameters, gap statistics.  Writes alt_analysis.json.
"""
import json, math
import numpy as np
from scipy import ndimage
from scipy.fft import dctn

k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 1e-3, 1.4
an = json.load(open('alt_functional.json'))
out = {}
cases = {'bd': 'BD_c01_k308', 'h3': 'H3_k16', 'h3ref': 'H3_chi1'}
for case, key in cases.items():
    d = np.load(f'alt_{case}.npz')
    m, p = d['m'], d['p']; N = m.shape[0]; L = 10.0
    st = an[key]['state']
    A, D0 = st['A'], st['D0']
    det = st['det']; d2_ = d2; d1_ = d1
    a2 = d1_ * d2_; a1 = -(d2_ * A + d1_ * D0); a0 = det
    disc = a1 * a1 - 4 * a2 * a0
    rec = {'mstar': st['m'], 'pstar': st['p'], 'A': A, 'D0': D0, 'tr': st['tr'], 'det': det,
           'm_mean': float(m.mean()), 'p_mean': float(p.mean()),
           'rms_m': float(m.std()), 'rms_p': float(p.std()),
           'm_range': [float(m.min()), float(m.max())], 'p_cv': float(p.std() / p.mean())}
    qm = (-a1 - math.sqrt(disc)) / (2 * a2) if disc > 0 else -1.0
    if disc > 0 and qm > 0:
        qp = (-a1 + math.sqrt(disc)) / (2 * a2)
        rec['band'] = [math.sqrt(qm), math.sqrt(qp)]
        qs = np.linspace(qm, qp, 20001)
        b = -(A + D0) + (d1_ + d2_) * qs; c = a0 + a1 * qs + a2 * qs ** 2
        lam = 0.5 * (-b + np.sqrt(np.maximum(b * b - 4 * c, 0)))
        rec['k_star'] = float(math.sqrt(qs[np.argmax(lam)])); rec['lam_star'] = float(lam.max())
    C_ = dctn(m - m.mean(), type=2, norm='ortho'); amp = np.abs(C_); amp[0, 0] = 0.0
    kk = math.pi * np.arange(N) / L
    KX, KY = np.meshgrid(kk, kk, indexing='ij'); K = np.sqrt(KX ** 2 + KY ** 2)
    top = np.argsort(amp.ravel())[::-1][:6]
    rec['top_modes'] = [[int(t // N), int(t % N), float(K.ravel()[t]), float(amp.ravel()[t])] for t in top]
    rec['k_top'] = rec['top_modes'][0][2]; rec['lam_top'] = 2 * math.pi / rec['k_top']
    if 'band' in rec:
        inb = (K >= rec['band'][0]) & (K <= rec['band'][1])
        rec['energy_share_band'] = float((amp[inb] ** 2).sum() / (amp.ravel()[1:] ** 2).sum())
    thr = 0.5 * (m.min() + m.max()); low = m < thr
    lab, nc = ndimage.label(low)
    sizes = ndimage.sum(low, lab, range(1, nc + 1)) if nc else np.array([])
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    inter = [sizes[c - 1] for c in range(1, nc + 1) if c not in border]
    bd = [sizes[c - 1] for c in range(1, nc + 1) if c in border]
    rec['gaps_int'] = len(inter); rec['gaps_bd'] = len(bd); rec['low_frac'] = float(low.mean())
    rec['gaps_est'] = (len(inter) + sum(bd) / np.mean(inter)) if inter else float(len(bd))
    rec['T'] = float(d['T']) if 'T' in d else None
    out[case] = rec
    print(case, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in rec.items() if k != 'top_modes'})
    print('   top:', [(a, b, round(k, 3), round(v, 3)) for a, b, k, v in rec['top_modes']])
json.dump(out, open('alt_analysis.json', 'w'), indent=1)
print('written alt_analysis.json')
