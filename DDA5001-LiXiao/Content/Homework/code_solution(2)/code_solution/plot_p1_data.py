"""Plot the unchanged HW3 training observations and their zero-based point IDs.

Run from any directory. This reads the supplied CSV in its original row order;
it does not generate, perturb, sort, or replace any observation.
"""
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault('MPLCONFIGDIR', str(ROOT / 'code_solution/.cache/matplotlib'))
os.environ.setdefault('XDG_CACHE_HOME', str(ROOT / 'code_solution/.cache'))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main():
    data = np.loadtxt(ROOT / 'data/p1/training.csv', delimiter=',', skiprows=1)
    if data.shape != (10, 2):
        raise ValueError('This illustration expects the original ten training pairs.')
    x, y = data.T
    # Offsets are in display points. IDs remain CSV row positions, not x-order.
    offsets = [(-26, -7), (-22, 21), (5, -18), (-27, -17), (24, 14),
               (16, 20), (18, 28), (34, -7), (-36, 24), (22, 12)]
    with plt.rc_context({'font.size': 12, 'axes.labelsize': 13,
                         'legend.fontsize': 11, 'axes.spines.top': False,
                         'axes.spines.right': False}):
        fig, ax = plt.subplots(figsize=(7.2, 4.3), constrained_layout=True)
        grid = np.linspace(-1.5, 1.5, 700)
        ax.plot(grid, grid**2, color='#2366a8', linewidth=2.1,
                label=r'Clean target: $y=x^2$', zorder=2)
        ax.scatter(x, y, s=40, c='#222222', edgecolors='white', linewidths=.6,
                   label=r'Training observations: $y_i=x_i^2+\varepsilon_i$', zorder=4)
        for point_id, ((xi, yi), offset) in enumerate(zip(data, offsets)):
            ax.annotate(str(point_id), xy=(xi, yi), xytext=offset,
                        textcoords='offset points', ha='center', va='center',
                        fontsize=12, zorder=6,
                        bbox={'boxstyle': 'circle,pad=.16', 'fc': 'white',
                              'ec': '#555555', 'lw': .55},
                        arrowprops={'arrowstyle': '->', 'color': '#444444',
                                    'lw': .8, 'mutation_scale': 7,
                                    'shrinkA': 5, 'shrinkB': 4})
        ax.set(xlim=(-1.5, 1.5), ylim=(-.5, 2.5), xlabel=r'$x$', ylabel=r'$y$')
        ax.set_xticks(np.arange(-1.5, 1.51, .5))
        ax.set_yticks(np.arange(-.5, 2.51, .5))
        ax.grid(alpha=.16, linewidth=.7)
        ax.legend(loc='upper center', frameon=True, framealpha=.98)
        destination = ROOT / 'fig/p1_data_target.png'
        fig.savefig(destination, dpi=300)
        plt.close(fig)
    print(f'Saved {destination}; point IDs 0--9 are CSV rows in unchanged order.')


if __name__ == '__main__':
    main()
