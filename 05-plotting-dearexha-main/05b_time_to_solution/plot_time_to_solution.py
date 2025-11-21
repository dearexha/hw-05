#!/usr/bin/env python3
"""
Plot script for time-to-solution scaling analysis.
Creates three plots:
1. Time to solution vs number of GPUs
2. Speedup vs number of GPUs (with ideal scaling)
3. Parallel efficiency vs number of GPUs
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Set up plotting style
plt.rcParams['figure.figsize'] = (15, 5)
plt.rcParams['font.size'] = 11

# Define data directory and file
data_dir = Path(__file__).parent / 'data'
data_file = data_dir / 'time_to_solution.txt'

# Read data
data = np.loadtxt(data_file, skiprows=1)
ngpu_raw = data[:, 0].astype(int)
tts_raw = data[:, 1]

# Organize data by GPU count
gpu_counts = sorted(set(ngpu_raw))
print(f"GPU counts: {gpu_counts}")

# Calculate statistics for each GPU count
mean_tts = []
std_tts = []

for ngpu in gpu_counts:
    times = tts_raw[ngpu_raw == ngpu]
    mean_tts.append(np.mean(times))
    std_tts.append(np.std(times))
    print(f"GPU {ngpu}: mean={np.mean(times):.4f}s, std={np.std(times):.4f}s, n={len(times)}")

mean_tts = np.array(mean_tts)
std_tts = np.array(std_tts)
gpu_counts = np.array(gpu_counts)

# Calculate speedup and efficiency
t1 = mean_tts[0]  # Time on 1 GPU
std_t1 = std_tts[0]  # Std dev of time on 1 GPU

speedup = t1 / mean_tts

# Calculate uncertainty in speedup using error propagation
# For S = t1/tn, σ_S = S * sqrt((σ_t1/t1)^2 + (σ_tn/tn)^2)
speedup_std = speedup * np.sqrt((std_t1/t1)**2 + (std_tts/mean_tts)**2)

# Calculate parallel efficiency
efficiency = speedup / gpu_counts

# Calculate uncertainty in efficiency using error propagation
# For P = t1/(n*tn), σ_P = P * sqrt((σ_t1/t1)^2 + (σ_tn/tn)^2)
# (same as speedup since we divide by constant n)
efficiency_std = efficiency * np.sqrt((std_t1/t1)**2 + (std_tts/mean_tts)**2)

# Create figure with 3 subplots
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# ==================== Plot 1: Time to Solution ====================
ax1 = axes[0]

# Plot with error bars (standard deviation)
ax1.errorbar(gpu_counts, mean_tts, yerr=std_tts, fmt='o-', color='#1f77b4',
             linewidth=2, markersize=8, capsize=5, capthick=2, label='Measured')

ax1.set_xlabel('Number of GPUs', fontsize=12)
ax1.set_ylabel('Time to Solution (s)', fontsize=12)
ax1.set_title('Time to Solution vs GPU Count', fontsize=13, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.set_xscale('log', base=2)
ax1.set_xticks(gpu_counts)
ax1.set_xticklabels(gpu_counts)
ax1.legend(loc='best')

# ==================== Plot 2: Speedup ====================
ax2 = axes[1]

# Plot measured speedup with error bars
ax2.errorbar(gpu_counts, speedup, yerr=speedup_std, fmt='o-', color='#2ca02c',
             linewidth=2, markersize=8, capsize=5, capthick=2, label='Measured Speedup')

# Plot ideal (linear) speedup
ideal_speedup = gpu_counts / gpu_counts[0]  # Linear scaling: S = n
ax2.plot(gpu_counts, ideal_speedup, 'k--', linewidth=2, label='Ideal Speedup', alpha=0.7)

ax2.set_xlabel('Number of GPUs', fontsize=12)
ax2.set_ylabel('Speedup (S = t₁/tₙ)', fontsize=12)
ax2.set_title('Speedup vs GPU Count', fontsize=13, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.set_xscale('log', base=2)
ax2.set_xticks(gpu_counts)
ax2.set_xticklabels(gpu_counts)
ax2.legend(loc='best')

# ==================== Plot 3: Parallel Efficiency ====================
ax3 = axes[2]

# Plot parallel efficiency with error bars
ax3.errorbar(gpu_counts, efficiency * 100, yerr=efficiency_std * 100,
             fmt='o-', color='#d62728', linewidth=2, markersize=8,
             capsize=5, capthick=2, label='Measured Efficiency')

# Plot ideal efficiency (100%)
ax3.axhline(100, color='k', linestyle='--', linewidth=2, label='Ideal Efficiency (100%)', alpha=0.7)

ax3.set_xlabel('Number of GPUs', fontsize=12)
ax3.set_ylabel('Parallel Efficiency (%)', fontsize=12)
ax3.set_title('Parallel Efficiency vs GPU Count', fontsize=13, fontweight='bold')
ax3.grid(True, alpha=0.3)
ax3.set_xscale('log', base=2)
ax3.set_xticks(gpu_counts)
ax3.set_xticklabels(gpu_counts)
ax3.set_ylim(0, 110)  # 0-110% range for efficiency
ax3.legend(loc='best')

# Adjust layout
plt.tight_layout()

# Save individual plots and combined plot
output_file = Path(__file__).parent / 'time_to_solution.pdf'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"\nCombined plot saved to {output_file}")

# Also save individual plots
fig1, ax = plt.subplots(figsize=(6, 5))
ax.errorbar(gpu_counts, mean_tts, yerr=std_tts, fmt='o-', color='#1f77b4',
            linewidth=2, markersize=8, capsize=5, capthick=2, label='Measured')
ax.set_xlabel('Number of GPUs', fontsize=12)
ax.set_ylabel('Time to Solution (s)', fontsize=12)
ax.set_title('Time to Solution vs GPU Count', fontsize=13, fontweight='bold')
ax.grid(True, alpha=0.3)
ax.set_xscale('log', base=2)
ax.set_xticks(gpu_counts)
ax.set_xticklabels(gpu_counts)
ax.legend(loc='best')
plt.tight_layout()
output_file1 = Path(__file__).parent / 'time_to_solution_tts.pdf'
plt.savefig(output_file1, dpi=300, bbox_inches='tight')
print(f"Time-to-solution plot saved to {output_file1}")
plt.close()

fig2, ax = plt.subplots(figsize=(6, 5))
ax.errorbar(gpu_counts, speedup, yerr=speedup_std, fmt='o-', color='#2ca02c',
            linewidth=2, markersize=8, capsize=5, capthick=2, label='Measured Speedup')
ax.plot(gpu_counts, ideal_speedup, 'k--', linewidth=2, label='Ideal Speedup', alpha=0.7)
ax.set_xlabel('Number of GPUs', fontsize=12)
ax.set_ylabel('Speedup (S = t₁/tₙ)', fontsize=12)
ax.set_title('Speedup vs GPU Count', fontsize=13, fontweight='bold')
ax.grid(True, alpha=0.3)
ax.set_xscale('log', base=2)
ax.set_xticks(gpu_counts)
ax.set_xticklabels(gpu_counts)
ax.legend(loc='best')
plt.tight_layout()
output_file2 = Path(__file__).parent / 'time_to_solution_speedup.pdf'
plt.savefig(output_file2, dpi=300, bbox_inches='tight')
print(f"Speedup plot saved to {output_file2}")
plt.close()

fig3, ax = plt.subplots(figsize=(6, 5))
ax.errorbar(gpu_counts, efficiency * 100, yerr=efficiency_std * 100,
            fmt='o-', color='#d62728', linewidth=2, markersize=8,
            capsize=5, capthick=2, label='Measured Efficiency')
ax.axhline(100, color='k', linestyle='--', linewidth=2, label='Ideal Efficiency (100%)', alpha=0.7)
ax.set_xlabel('Number of GPUs', fontsize=12)
ax.set_ylabel('Parallel Efficiency (%)', fontsize=12)
ax.set_title('Parallel Efficiency vs GPU Count', fontsize=13, fontweight='bold')
ax.grid(True, alpha=0.3)
ax.set_xscale('log', base=2)
ax.set_xticks(gpu_counts)
ax.set_xticklabels(gpu_counts)
ax.set_ylim(0, 110)
ax.legend(loc='best')
plt.tight_layout()
output_file3 = Path(__file__).parent / 'time_to_solution_efficiency.pdf'
plt.savefig(output_file3, dpi=300, bbox_inches='tight')
print(f"Efficiency plot saved to {output_file3}")
plt.close()
