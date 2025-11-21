#!/usr/bin/env python3
"""
Plot script for STREAM benchmark data.
Creates a plot showing effective memory bandwidth vs working set size for all kernels.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Set up plotting style
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 11
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['lines.markersize'] = 6

# Define data directory
data_dir = Path(__file__).parent / 'data'

# Define kernels and their display properties
kernels = ['copy', 'scale', 'add', 'triad']
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
markers = ['o', 's', '^', 'v']

# Create figure
fig, ax = plt.subplots()

# Read and plot data for each kernel
for kernel, color, marker in zip(kernels, colors, markers):
    data_file = data_dir / f'{kernel}.txt'

    # Read data (skip header line, and only read numeric columns)
    # Columns: kernel(0), n(1), KiB(2), niter(3), tperiter(4), gb_s(5)
    data = np.loadtxt(data_file, skiprows=1, usecols=(2, 5))

    # Extract columns: KiB (column 0) and gb_s (column 1)
    kib = data[:, 0]
    gb_s = data[:, 1]

    # Plot with markers
    ax.plot(kib, gb_s, label=kernel.upper(), color=color, marker=marker,
            markevery=1, alpha=0.8, linewidth=1.5, markersize=5)

# Set logarithmic scale for x-axis to better visualize cache hierarchies
ax.set_xscale('log')

# Add vertical lines to indicate typical cache sizes for JURECA-DC
# AMD EPYC 7742: L1D=32 KiB, L2=512 KiB, L3=16 MiB per chiplet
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
ax.set_title('STREAM Benchmark: Memory Bandwidth vs Working Set Size', fontsize=13)

# Add legend
ax.legend(loc='best', framealpha=0.9)

# Add grid for better readability
ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

# Set reasonable y-axis limits
ax.set_ylim(bottom=0)

# Tight layout to prevent label cutoff
plt.tight_layout()

# Save figure
output_file = Path(__file__).parent / 'stream.pdf'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"Plot saved to {output_file}")
