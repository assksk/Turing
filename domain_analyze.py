"""Analysis of the fixed-h domain-size scan (L=5,10,15,20; h=0.1, reflection ghosts).

For each L: exact number of linearly unstable Neumann modes N(L) (Prop. 4.4),
its asymptotic value, the dominant wavenumber and wavelength of the saturated
state in the Neumann cosine basis (type-II DCT, k = pi*sqrt(nx^2+ny^2)/L),
connected low-biomass gaps (count, density), and boundary-free interior gaps.
Writes domain_analysis.json.
"""
import numpy as np, math, json
from scipy import ndimage
from scipy.fft import dctn

k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 0.001, 1.4
ms, ps = 0.6144078704, 3.330056155
A = -k2 * ms + k3 * ps * ms / (ms + 1) ** 2
B = -k3 * ms / (ms + 1)
C = k3 * ps / (ms + 1) ** 2
D0 = k4 - 2 * k4 * k5 * ps + k3 * ms / (ms + 1) - k6
tr, det = A + D0, A * D0 - B * C
a2, a1, a0 = d1 * d2, -(d2 * A + d1 * D0), det
qm = (-a1 - math.sqrt(a1 * a1 - 4 * a2 * a0)) / (2 * a2)
qp = (-a1 + math.sqrt(a1 * a1 - 4 * a2 * a0)) / (2 * a2)

def count_modes(L):
    nmax = int(math.ceil(math.sqrt(qp) * L / math.pi)) + 2
    cnt = 0
    for nx in range(nmax + 1):
        for ny in range(nmax + 1):
            if nx == 0 and ny == 0:
                continue
            q = math.pi ** 2 * (nx * nx + ny * ny) / L ** 2
            if qm < q < qp:
                cnt += 1
    return cnt

out = {}
for L in [5, 10, 15, 20]:
    d = np.load(f'domain_L{L}.npz')
    m, p, ts, rm, rp = d['m'], d['p'], d['ts'], d['rms_m'], d['rms_p']
    N = m.shape[0]
    h = L / (N - 1)
    rec = {'N_grid': int(N), 'h': h}
    rec['m_mean'] = float(m.mean()); rec['m_min'] = float(m.min()); rec['m_max'] = float(m.max())
    rec['m_std'] = float(m.std()); rec['p_mean'] = float(p.mean()); rec['p_range'] = float(p.max() - p.min())
    rec['rms_m_end'] = [float(rm[np.argmin(abs(ts - t))]) for t in (1000, 1100, 1150, 1200)]
    rec['N_exact'] = count_modes(L)
    rec['N_asym'] = L * L * (qp - qm) / (4 * math.pi)
    rec['density_modes_exact'] = rec['N_exact'] / L ** 2
    rec['density_asym'] = (qp - qm) / (4 * math.pi)

    # Neumann cosine spectrum of the terminal algal field
    C_ = dctn(m - m.mean(), type=2, norm='ortho')
    amp = np.abs(C_); amp[0, 0] = 0.0
    kk = math.pi * np.arange(N) / L
    KX, KY = np.meshgrid(kk, kk, indexing='ij'); K = np.sqrt(KX ** 2 + KY ** 2)
    i, j = np.unravel_index(np.argmax(amp), amp.shape)
    rec['k_top'] = float(K[i, j]); rec['amp_top'] = float(amp[i, j]); rec['k_top_index'] = [int(i), int(j)]
    rec['k_dom'] = rec['k_top']; rec['lambda_dom'] = 2 * math.pi / rec['k_top']
    # radial power spectrum in the cosine basis (diagnostic)
    P = amp ** 2
    sel = (K > 0.4) & (K < 8.0)
    bins = np.arange(0.4, 8.0, 0.04)
    idx = np.digitize(K[sel], bins)
    Pavg = np.array([P[sel][idx == i].mean() for i in range(1, len(bins))])
    ks = 0.5 * (bins[:-1] + bins[1:])
    rec['k_radial_peak'] = float(ks[np.argmax(Pavg)])
    top = np.argsort(amp.ravel())[::-1][:6]
    rec['top_modes'] = [[int(t // N), int(t % N), float(K.ravel()[t]), float(amp.ravel()[t])] for t in top]

    # low-biomass gaps
    thr = 0.5 * (m.min() + m.max())
    low = m < thr
    lab, n = ndimage.label(low)
    sizes = ndimage.sum(low, lab, range(1, n + 1)) if n else np.array([])
    border = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]])))
    interior, boundary = [], []
    for c in range(1, n + 1):
        if c in border:
            boundary.append(float(sizes[c - 1]))
        else:
            interior.append(float(sizes[c - 1]))
    rec['thr'] = thr
    rec['low_fraction'] = float(low.mean())
    rec['n_low_total'] = int(n)
    rec['n_low_interior'] = len(interior)
    rec['n_low_boundary'] = len(boundary)
    rec['interior_areas'] = sorted(interior)
    rec['boundary_areas'] = sorted(boundary)
    rec['mean_interior_area'] = float(np.mean(interior)) if interior else None
    # hex lattice estimate from k_dom: spacing a = 4 pi / (sqrt(3) k), spots per area = 2/(sqrt(3) a^2)
    a_nn = 4 * math.pi / (math.sqrt(3) * rec['k_dom'])
    rec['a_nn'] = a_nn
    rec['hex_density_from_k'] = 2 / (math.sqrt(3) * a_nn ** 2)
    rec['hex_count_from_k'] = rec['hex_density_from_k'] * L ** 2
    rec['hex_count'] = rec['hex_count_from_k']
    if interior:
        rec['n_spots_est'] = len(interior) + sum(boundary) / np.mean(interior)
        rec['density_spots'] = rec['n_spots_est'] / L ** 2
        rec['est_spots'] = rec['n_spots_est']
        rec['spot_density'] = rec['density_spots']
    out[f'L{L}'] = rec
    print(f"L={L}: N_exact={rec['N_exact']} ({rec['density_modes_exact']:.3f}/area), N_asym={rec['N_asym']:.1f}; "
          f"k_top={rec['k_top']:.3f} idx={rec['k_top_index']} lambda={rec['lambda_dom']:.3f}; "
          f"gaps interior={rec['n_low_interior']} boundary={rec['n_low_boundary']} "
          f"mean_interior_area={rec['mean_interior_area']} est spots={rec['n_spots_est']:.1f} "
          f"density={rec['density_spots']:.3f} hex_pred={rec['hex_count_from_k']:.1f}")

json.dump(out, open('domain_analysis.json', 'w'), indent=1)
print('written domain_analysis.json')
