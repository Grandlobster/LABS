import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches

def add_compass(ax, x=0.9, y=0.9, size=0.05):
    """Add a simple compass rose (N, S, E, W) to the axes."""
    ax.annotate('N', xy=(x, y + size), xycoords='axes fraction', ha='center', fontsize=10, fontweight='bold')
    ax.annotate('S', xy=(x, y - size), xycoords='axes fraction', ha='center', fontsize=10, fontweight='bold')
    ax.annotate('E', xy=(x + size, y), xycoords='axes fraction', va='center', fontsize=10, fontweight='bold')
    ax.annotate('W', xy=(x - size, y), xycoords='axes fraction', va='center', fontsize=10, fontweight='bold')

def color_index_legend(ax, cmap_name, vmin, vmax, bins=5, label="PM (µg/m³)"):
    """Draw a short table-like color index legend inside an axis."""
    cmap = plt.get_cmap(cmap_name)
    norm = plt.Normalize(vmin, vmax)
    bounds = np.linspace(vmin, vmax, bins + 1)

    patches = []
    labels = []
    for i in range(bins):
        color = cmap(norm((bounds[i] + bounds[i+1]) / 2))
        patches.append(mpatches.Patch(color=color))
        labels.append(f"{bounds[i]:.1f} – {bounds[i+1]:.1f}")

    legend = ax.legend(patches, labels, title=label, fontsize=8, loc="center")
    legend.get_title().set_fontsize(9)
    ax.axis("off")

def generate_pm_contour_plots():
    data = {
        'latitude': np.random.uniform(34.0, 34.5, 1000),
        'longitude': np.random.uniform(-118.5, -118.0, 1000),
        'PM2.5': np.random.normal(15, 5, 1000),
        'PM1': np.random.normal(10, 3, 1000),
        'PM10': np.random.normal(25, 8, 1000)
    }
    df = pd.DataFrame(data)

    fig, axes = plt.subplots(2, 3, figsize=(20, 10), gridspec_kw={'height_ratios': [3, 1]})
    fig.suptitle('Contour Dispersion Graphs with Color Index Legends', fontsize=16)

    pm_cols = ['PM2.5', 'PM1', 'PM10']
    cmaps = ['viridis', 'plasma', 'inferno']

    for j, (pm, cmap) in enumerate(zip(pm_cols, cmaps)):
        ax = axes[0, j]
        legend_ax = axes[1, j]

        # KDE plot
        kde = sns.kdeplot(
            data=df,
            x='longitude',
            y='latitude',
            fill=True,
            levels=10,
            ax=ax,
            cmap=cmap
        )
        sns.kdeplot(
            data=df,
            x='longitude',
            y='latitude',
            levels=10,
            ax=ax,
            colors='black',
            linewidths=1
        )

        cbar = fig.colorbar(kde.collections[0], ax=ax)
        cbar.set_label(f'{pm} Density Index')

        ax.set_title(f'{pm} Dispersion')
        ax.set_xlabel('Longitude')
        ax.set_ylabel('Latitude')
        add_compass(ax)

        # Add range-based color index legend under the plot
        vmin, vmax = df[pm].min(), df[pm].max()
        color_index_legend(legend_ax, cmap, vmin, vmax, bins=4, label=f"{pm} (µg/m³)")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    output_filename = 'check1.png'
    plt.savefig(output_filename, dpi=300)
    print(f"Plots saved as '{output_filename}'")

if __name__ == '__main__':
    generate_pm_contour_plots()
