#!/usr/bin/env python3
"""
Plot script for STREAM benchmark data with variance from multiple runs.
Shows mean effective memory bandwidth with standard deviation as error bounds.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import glob

# Set up plotting style
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 11
plt.rcParams['lines.linewidth'] = 2

# Define data directory
data_dir = Path(__file__).parent / 'data'

# Define kernels and their display properties
kernels = ['copy', 'scale', 'add', 'triad']
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
markers = ['o', 's', '^', 'v']

# Create figure
fig, ax = plt.subplots()

# Process each kernel
for kernel, color, marker in zip(kernels, colors, markers):
    # Find all data files for this kernel
    pattern = str(data_dir / f'{kernel}_2025_gcc13_*.txt')
    files = sorted(glob.glob(pattern))

    if not files:
        print(f"Warning: No files found for kernel {kernel}")
        continue

    print(f"Processing {len(files)} files for kernel {kernel}")

    # Read all data files and organize by working set size
    all_data = {}  # dict: kib -> list of gb_s values

    for file in files:
        data = np.loadtxt(file, skiprows=1, usecols=(2, 5))
        kib_values = data[:, 0]
        gb_s_values = data[:, 1]

        for kib, gb_s in zip(kib_values, gb_s_values):
            if kib not in all_data:
                all_data[kib] = []
            all_data[kib].append(gb_s)

    # Calculate mean and standard deviation for each working set size
    kib_sorted = sorted(all_data.keys())
    means = []
    stds = []

    for kib in kib_sorted:
        values = np.array(all_data[kib])
        means.append(np.mean(values))
        stds.append(np.std(values))

    kib_array = np.array(kib_sorted)
    means_array = np.array(means)
    stds_array = np.array(stds)

    # Plot mean with shaded region for standard deviation
    ax.plot(kib_array, means_array, label=kernel.upper(), color=color,
            marker=marker, markevery=1, linewidth=1.5, markersize=5, alpha=0.8)

    # Add shaded region for ±1 standard deviation
    ax.fill_between(kib_array, means_array - stds_array, means_array + stds_array,
                     color=color, alpha=0.15)

# Set logarithmic scale for x-axis
ax.set_xscale('log')

# Add vertical lines for cache sizes (AMD EPYC 7742)
l1_size = 32  # KiB
l2_size = 512  # KiB
l3_size = 16 * 1024  # KiB (16 MiB)

ax.axvline(l1_size, color='gray', linestyle='--', linewidth=1, alpha=0.5)
ax.axvline(l2_size, color='gray', linestyle='--', linewidth=1, alpha=0.5)
ax.axvline(l3_size, color='gray', linestyle='--', linewidth=1, alpha=0.5)

# Add text labels for cache regions
ax.text(l1_size/2, ax.get_ylim()[1]*0.95, 'L1D',
        ha='center', va='top', fontsize=9, color='gray')
ax.text(np.sqrt(l1_size*l2_size), ax.get_ylim()[1]*0.95, 'L2',
        ha='center', va='top', fontsize=9, color='gray')
ax.text(np.sqrt(l2_size*l3_size), ax.get_ylim()[1]*0.95, 'L3',
        ha='center', va='top', fontsize=9, color='gray')
ax.text(l3_size*4, ax.get_ylim()[1]*0.95, 'Streaming',
        ha='center', va='top', fontsize=9, color='gray')

# Set labels and title
ax.set_xlabel('Working Set Size (KiB)', fontsize=12)
ax.set_ylabel('Effective Memory Bandwidth (GB/s)', fontsize=12)
ax.set_title('STREAM Benchmark: Memory Bandwidth with Variance (Mean ± 1σ)', fontsize=13)

# Add legend
ax.legend(loc='best', framealpha=0.9)

# Add grid for better readability
ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

# Set reasonable y-axis limits
ax.set_ylim(bottom=0)

# Tight layout
plt.tight_layout()

# Save figure
output_file = Path(__file__).parent / 'stream_variance.pdf'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"Plot saved to {output_file}")
