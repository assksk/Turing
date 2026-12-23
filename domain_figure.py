"""Figure for the fixed-h domain-size scan (L=5,10,15,20; h=0.1; T=1200).

Left: terminal algal fields (a)-(d).  Right: (e) exact number of unstable
Neumann modes N(L) against L^2 with the asymptotic slope (k_+^2-k_-^2)/(4 pi),
(f) estimated number of low-biomass gaps against L^2 with the hexagonal
prediction from the measured dominant wavenumber and a linear fit through 0.
Writes Domain_Size_Scan.pdf / .png.
"""
import json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8,
                     'axes.linewidth': 0.6, 'pdf.fonttype': 42, 'ps.fonttype': 42})

an = json.load(open('domain_analysis.json'))
Ls = [5, 10, 15, 20]

W, H = 7.0, 4.45
fig = plt.figure(figsize=(W, H))

norm = Normalize(vmin=0.0, vmax=0.875)
cmap = cm.viridis

pw, ph = 0.165, 0.165 * W / H
xs = [0.078, 0.078 + pw + 0.052]
ys = [0.615, 0.615 - ph - 0.105]

for i, L in enumerate(Ls):
    d = np.load(f'domain_L{L}.npz')
    m = d['m']
    r, c = i // 2, i % 2
    ax = fig.add_axes([xs[c], ys[r], pw, ph])
    im = ax.imshow(m.T, origin='lower', extent=[0, L, 0, L], cmap=cmap, norm=norm,
                   interpolation='bilinear')
    ax.set_title(f'({chr(97 + i)}) $L={L}$', fontsize=8, pad=2)
    ax.set_xlabel('$x$', labelpad=0)
    ax.set_ylabel('$y$', labelpad=1)
    ax.tick_params(length=2, pad=1)
    tk = [0, L / 2, L]
    tl = [f'{v:g}' for v in tk]
    ax.set_xticks(tk); ax.set_xticklabels(tl)
    ax.set_yticks(tk); ax.set_yticklabels(tl)

cax = fig.add_axes([0.475, 0.31, 0.0085, 0.40])
cb = fig.colorbar(im, cax=cax)
cb.set_label('$m$', fontsize=7, labelpad=1)
cb.ax.tick_params(labelsize=6, length=2)

A2 = np.array([L ** 2 for L in Ls], float)
Nex = np.array([an[f'L{L}']['N_exact'] for L in Ls], float)
k2diff = 19.42782782 - 4.302499698

# (e) modal count
axe = fig.add_axes([0.605, ys[0], 0.375, ph])
axe.plot(A2, k2diff / (4 * math.pi) * A2, '-', color='0.6', lw=0.9,
         label=r'asymptote $(k_+^2-k_-^2)L^2/(4\pi)$')
axe.plot(A2, Nex, 'o-', color='C3', ms=4, lw=1.0, label='exact count $N(L)$')
axe.set_xlabel('$L^2$', labelpad=1)
axe.set_ylabel('unstable modes $N$', labelpad=1)
axe.set_title('(e)', loc='left', fontsize=8, pad=2)
axe.legend(fontsize=5.6, frameon=False, loc='upper left', handlelength=1.6)
axe.tick_params(length=2, pad=1)

# (f) spot count
axf = fig.add_axes([0.605, ys[1], 0.375, ph])
S = np.array([an[f'L{L}']['est_spots'] for L in Ls], float)
Hx = np.array([an[f'L{L}']['hex_count'] for L in Ls], float)
dens = np.array([an[f'L{L}']['spot_density'] for L in Ls], float)
dbar = float(np.sum(S) / np.sum(A2))
axf.plot(A2, dbar * A2, '--', color='0.55', lw=0.9,
         label=f'linear fit, slope {dbar:.3f} per unit area')
axf.plot(A2, S, 's-', color='C0', ms=4, lw=1.0, label='gaps counted from fields')
axf.plot(A2, Hx, '^', color='C2', ms=4, mfc='none', ls='none',
         label=r'hexagonal estimate from $k_{\rm top}$')
axf.set_xlabel('$L^2$', labelpad=1)
axf.set_ylabel('patches (low-biomass gaps)', labelpad=1)
axf.set_title('(f)', loc='left', fontsize=8, pad=2)
axf.legend(fontsize=5.6, frameon=False, loc='upper left', handlelength=1.6)
axf.tick_params(length=2, pad=1)
axf.set_ylim(0, 80)

fig.savefig('Domain_Size_Scan.pdf')
fig.savefig('Domain_Size_Scan.png', dpi=200)
print('slope (spots/area) =', round(dbar, 4), ' densities =', [round(float(x), 3) for x in dens])
print('max rel dev of N_exact from asymptote =',
      round(float(np.max(np.abs(Nex - k2diff / (4 * math.pi) * A2) / Nex)), 4))
print('ratio S/A2 range', round(float(dens.min()), 3), round(float(dens.max()), 3))
