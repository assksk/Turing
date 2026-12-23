"""Analysis of the saturated-state grid convergence runs (L=5, h=0.2,0.1,0.05).

For each mesh: final rms amplitude, dominant wavenumber and wavelength in the
Neumann cosine basis (type-II DCT, wavenumbers k = pi*sqrt(nx^2+ny^2)/L),
amplitude-weighted mean wavenumber, low-biomass gap count and area, and the
RMS difference of the final fields between successive meshes on the common
nodes.  Writes grid_sat.json.
"""
import json, math
import numpy as np
from scipy import ndimage
from scipy.fft import dctn

out = {}
prev = None
for h in (0.2, 0.1, 0.05):
    d = np.load(f'gridsat_h{str(h).replace(".", "p")}.npz')
    m, p = d['m'], d['p']
    N = m.shape[0]; hh = 5.0 / (N - 1); L = 5.0
    C = dctn(m - m.mean(), type=2, norm='ortho')
    amp = np.abs(C); amp[0, 0] = 0.0
    kk = math.pi * np.arange(N) / L
    KX, KY = np.meshgrid(kk, kk, indexing='ij'); K = np.sqrt(KX ** 2 + KY ** 2)
    i, j = np.unravel_index(np.argmax(amp), amp.shape)
    ktop = float(K[i, j])
    sel = K > 1.0
    kbar = float((amp[sel] * K[sel]).sum() / amp[sel].sum())
    Eamp = amp ** 2
    share_band = float(Eamp[(K >= 2.074) & (K <= 4.408)].sum() / Eamp.sum())
    top = np.argsort(amp.ravel())[::-1][:4]
    top_modes = [[int(t // N), int(t % N), float(K.ravel()[t]), float(amp.ravel()[t])] for t in top]
    thr = 0.5 * (m.min() + m.max()); low = m < thr
    lab, nc = ndimage.label(low)
    sizes = ndimage.sum(low, lab, range(1, nc + 1)) if nc else np.array([])
    border = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]])))
    inter = [sizes[c - 1] for c in range(1, nc + 1) if c not in border]
    bd = [sizes[c - 1] for c in range(1, nc + 1) if c in border]
    est = len(inter) + sum(bd) / float(np.mean(inter)) if inter else float('nan')
    rec = dict(h=hh, N=N, rms=float(m.std()), rms_p=float(p.std()), k_top=ktop,
               lam=2 * math.pi / ktop, k_top_index=[int(i), int(j)], kbar=kbar,
               band_share=share_band, top_modes=top_modes,
               gaps_int=len(inter), gaps_bd=len(bd),
               mean_area=float(np.mean(inter)) if inter else None, gaps_est=float(est),
               low_frac=float(low.mean()), m_range=[float(m.min()), float(m.max())])
    ts = d['ts']; rm = d['rms_m']
    late = rm[ts >= 2000]
    rec['rms_late_mean'] = float(late.mean()); rec['rms_late_std'] = float(late.std())
    rec['rms_history'] = [[float(t), float(x)] for t, x in zip(ts[::40], rm[::40])]
    if prev is not None:
        mf = m if N > prev['N'] else prev['m']
        mc = prev['m'] if N > prev['N'] else m
        step = (N - 1) // (prev['N'] - 1)
        rec['diff_rms_common'] = float(np.sqrt(np.mean((mf[::step, ::step] - mc) ** 2)))
        rec['diff_rel'] = rec['diff_rms_common'] / float(m.std())
    out[f'h{h}'] = rec
    prev = dict(N=N, m=m)
    print(f"h={hh:.2f} N={N:3d}: rms={rec['rms']:.4f} k_top={ktop:.3f} ({i},{j}) Lam={rec['lam']:.3f} "
          f"kbar={kbar:.3f} gaps int={len(inter)} bd={len(bd)} est={est:.2f} meanA={rec['mean_area']} "
          f"late rms={rec['rms_late_mean']:.4f}+-{rec['rms_late_std']:.4f} "
          + (f"diff={rec['diff_rms_common']:.3e} rel={rec['diff_rel']:.3f}" if 'diff_rms_common' in rec else '')
          + f" bandshare={share_band:.3f} top4={[(a,b,round(k,2)) for a,b,k,_ in top_modes[:4]]}")

hs = ['0.2', '0.1', '0.05']
d1 = out['h0.2']['rms_late_mean'] - out['h0.1']['rms_late_mean']
d2 = out['h0.1']['rms_late_mean'] - out['h0.05']['rms_late_mean']
print('amplitude differences 0.2->0.1, 0.1->0.05:', round(d1, 5), round(d2, 5),
      'ratio', round(d1 / d2, 2), 'apparent order', round(math.log2(d1 / d2), 2),
      'Richardson limit', round(out['h0.05']['rms_late_mean'] - d2 * d2 / (d1 - d2) if d1 > 0 else float('nan'), 4))
print('relative amplitude excess vs h=0.05:',
      [round(100 * (out[f'h{h}']['rms_late_mean'] / out['h0.05']['rms_late_mean'] - 1), 2) for h in ('0.2', '0.1')])
json.dump(out, open('grid_sat.json', 'w'), indent=1)
print('written grid_sat.json')
