"""Figure for the alternative-functional-response runs: terminal fields and rms histories."""
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8,
                     'axes.linewidth': 0.6, 'pdf.fonttype': 42, 'ps.fonttype': 42})

d_bd = np.load('alt_bd.npz'); d_h3 = np.load('alt_h3.npz'); d_ref = np.load('alt_h3ref.npz')

fig = plt.figure(figsize=(7.4, 2.45))

# (a) BD labyrinth
ax = fig.add_axes([0.065, 0.20, 0.225, 0.70])
im = ax.imshow(d_bd['m'].T, origin='lower', extent=[0, 10, 0, 10], cmap='viridis',
               interpolation='bilinear')
ax.set_title(r'(a) BD, $c=0.1$, $k_3=0.8$', fontsize=7.5, pad=2)
ax.set_xlabel('$x$', labelpad=0); ax.set_ylabel('$y$', labelpad=1)
ax.tick_params(length=2, pad=1, labelsize=6)
cb = fig.colorbar(im, ax=ax, fraction=0.042, pad=0.025)
cb.ax.tick_params(labelsize=5.5, length=2); cb.set_label('$m$', fontsize=6, labelpad=1)

# (b) H3 spotted
ax = fig.add_axes([0.365, 0.20, 0.225, 0.70])
im = ax.imshow(d_h3['m'].T, origin='lower', extent=[0, 10, 0, 10], cmap='viridis',
               interpolation='bilinear')
ax.set_title(r'(b) H III, $\chi=0.8$, $k_1=1.6$', fontsize=7.5, pad=2)
ax.set_xlabel('$x$', labelpad=0); ax.set_ylabel('$y$', labelpad=1)
ax.tick_params(length=2, pad=1, labelsize=6)
cb = fig.colorbar(im, ax=ax, fraction=0.042, pad=0.025)
cb.ax.tick_params(labelsize=5.5, length=2); cb.set_label('$m$', fontsize=6, labelpad=1)

# (c) rms histories
ax = fig.add_axes([0.715, 0.20, 0.265, 0.70])
b = d_bd['ts'] <= 800; ax.semilogy(d_bd['ts'][b], d_bd['rms_m'][b], color='C0', lw=1.2,
                                   label='BD (unstable)')
h = d_h3['ts'] <= 800; ax.semilogy(d_h3['ts'][h], d_h3['rms_m'][h], color='C3', lw=1.2,
                                   label='H III, $k_1=1.6$')
r = d_ref['ts'] <= 300; ax.semilogy(d_ref['ts'][r], np.maximum(d_ref['rms_m'][r], 1e-16),
                                    color='0.35', lw=1.2, label='H III, $k_1=0.4$ (control)')
ax.axhline(5e-3, color='0.7', lw=0.6, ls=':')
ax.set_xlim(0, 800); ax.set_ylim(1e-15, 1.0)
ax.set_xlabel('$t$', labelpad=0); ax.set_ylabel('rms$(m-m^*)$', labelpad=1)
ax.set_title('(c) amplitude histories', fontsize=7.5, pad=2)
ax.tick_params(length=2, pad=1, labelsize=6)
ax.legend(fontsize=5.4, frameon=False, loc='lower left', handlelength=1.4, borderaxespad=0.2)

fig.savefig('Alt_Responses.pdf')
fig.savefig('Alt_Responses.png', dpi=220)
print('saved Alt_Responses.pdf/.png')
