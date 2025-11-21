#!/usr/bin/env python3
"""
Plot script for square matrix multiplication (SQMM) benchmark data.
Shows performance in Gflop/s vs working set size for different implementations and
optimization levels.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Set up plotting style
plt.rcParams['figure.figsize'] = (14, 6)
plt.rcParams['font.size'] = 11

# Define data directory
data_dir = Path(__file__).parent / 'data'

# Define optimization levels and implementations
opt_levels = ['opt0', 'opt1', 'opt2', 'opt3']
opt_labels = ['-O0', '-O1', '-O2', '-O3']
implementations = [
    ('sqmm', 'Standard (ijk loop order)'),
    ('sqmm_ic', 'Cache-optimized (ikj loop order)')
]
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
markers = ['o', 's', '^', 'v']

# Create figure with 2 subplots (one per implementation)
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Process each implementation
for impl_idx, (impl_name, impl_label) in enumerate(implementations):
    ax = axes[impl_idx]

    # Process each optimization level
    for opt_idx, (opt_level, opt_label) in enumerate(zip(opt_levels, opt_labels)):
        data_file = data_dir / f'output_{opt_level}_{impl_name}.txt'

        if not data_file.exists():
            print(f"Warning: File not found: {data_file}")
            continue

        # Read data (skip header)
        # Columns: n, MiB, niter, tperflop, gflop_s
        data = np.loadtxt(data_file, skiprows=1)

        # Extract columns and convert MiB to KiB
        mib = data[:, 1]
        kib = mib * 1024  # Convert MiB to KiB
        gflop_s = data[:, 4]

        # Plot
        ax.plot(kib, gflop_s, label=opt_label, color=colors[opt_idx],
                marker=markers[opt_idx], linewidth=2, markersize=6, alpha=0.8)

    # Set logarithmic scale for x-axis
    ax.set_xscale('log')

    # Set labels
    ax.set_xlabel('Working Set Size (KiB)', fontsize=12)
    ax.set_ylabel('Performance (Gflop/s)', fontsize=12)
    ax.set_title(impl_label, fontsize=12, fontweight='bold')

    # Add grid
    ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

    # Add legend
    ax.legend(loc='best', framealpha=0.9, title='Optimization')

    # Set reasonable y-axis limits
    ax.set_ylim(bottom=0)

    # Add cache size reference lines if helpful
    # (Note: For matrix multiplication, cache effects are complex due to 3 matrices)
    l1_size = 32  # KiB
    l2_size = 512  # KiB
    l3_size = 16 * 1024  # KiB
    ax.axvline(l1_size, color='gray', linestyle=':', linewidth=1, alpha=0.3)
    ax.axvline(l2_size, color='gray', linestyle=':', linewidth=1, alpha=0.3)
    ax.axvline(l3_size, color='gray', linestyle=':', linewidth=1, alpha=0.3)

# Add overall title
fig.suptitle('Square Matrix Multiplication: Performance vs Working Set Size',
             fontsize=14, fontweight='bold')

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save figure
output_file = Path(__file__).parent / 'sqmm_perf.pdf'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"Plot saved to {output_file}")
