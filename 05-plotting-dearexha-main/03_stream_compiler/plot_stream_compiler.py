#!/usr/bin/env python3
"""
Plot script for STREAM benchmark comparing different compilers.
Creates a 2x2 grid of subplots, one for each kernel, comparing compiler performance.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import glob
import re

# Set up plotting style
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 10

# Define data directory
data_dir = Path(__file__).parent / 'data'

# Define kernels and compilers
kernels = ['copy', 'scale', 'add', 'triad']
compiler_configs = [
    ('2024_gcc12', 'GCC 12.3.0 (2024)', '#1f77b4', 'o'),
    ('2024_clang16', 'Clang 16.0.6 (2024)', '#ff7f0e', 's'),
    ('2025_gcc13', 'GCC 13.3.0 (2025)', '#2ca02c', '^'),
    ('2025_clang18', 'Clang 18.1.8 (2025)', '#d62728', 'v'),
]

# Create figure with 2x2 subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

# Cache sizes for reference lines
l1_size = 32  # KiB
l2_size = 512  # KiB
l3_size = 16 * 1024  # KiB

# Process each kernel
for idx, kernel in enumerate(kernels):
    ax = axes[idx]

    # Process each compiler configuration
    for compiler_id, compiler_label, color, marker in compiler_configs:
        # Find all data files for this kernel and compiler
        pattern = str(data_dir / f'{kernel}_{compiler_id}_*.txt')
        files = sorted(glob.glob(pattern))

        if not files:
            print(f"Warning: No files found for {kernel} with {compiler_id}")
            continue

        print(f"Processing {len(files)} files for {kernel} with {compiler_id}")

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

        # Calculate mean and standard deviation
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
        ax.plot(kib_array, means_array, label=compiler_label, color=color,
                marker=marker, markevery=2, linewidth=1.5, markersize=4, alpha=0.8)
        ax.fill_between(kib_array, means_array - stds_array, means_array + stds_array,
                         color=color, alpha=0.1)

    # Set logarithmic scale for x-axis
    ax.set_xscale('log')

    # Add cache boundary lines
    ax.axvline(l1_size, color='gray', linestyle='--', linewidth=0.8, alpha=0.4)
    ax.axvline(l2_size, color='gray', linestyle='--', linewidth=0.8, alpha=0.4)
    ax.axvline(l3_size, color='gray', linestyle='--', linewidth=0.8, alpha=0.4)

    # Add cache region labels (only on top row)
    if idx < 2:
        ax.text(l1_size/2, ax.get_ylim()[1]*0.95, 'L1D',
                ha='center', va='top', fontsize=8, color='gray')
        ax.text(np.sqrt(l1_size*l2_size), ax.get_ylim()[1]*0.95, 'L2',
                ha='center', va='top', fontsize=8, color='gray')
        ax.text(np.sqrt(l2_size*l3_size), ax.get_ylim()[1]*0.95, 'L3',
                ha='center', va='top', fontsize=8, color='gray')

    # Set labels
    ax.set_ylabel('Bandwidth (GB/s)', fontsize=11)
    if idx >= 2:  # Bottom row
        ax.set_xlabel('Working Set Size (KiB)', fontsize=11)

    # Add kernel name as subtitle
    ax.set_title(f'{kernel.upper()} Kernel', fontsize=12, fontweight='bold')

    # Add grid
    ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

    # Add legend (only on first subplot to avoid repetition)
    if idx == 0:
        ax.legend(loc='upper right', fontsize=9, framealpha=0.9)

    # Set reasonable y-axis limits
    ax.set_ylim(bottom=0)

# Add overall title
fig.suptitle('STREAM Benchmark: Compiler Comparison (Mean ± 1σ)',
             fontsize=14, fontweight='bold', y=0.995)

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.99])

# Save figure
output_file = Path(__file__).parent / 'stream_compiler.pdf'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"Plot saved to {output_file}")
