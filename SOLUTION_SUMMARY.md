# HPC Plotting Assignment - Solution Summary

## Completed Exercises

### Exercise 5.1: STREAM Benchmark (6 points)
**Files Created:**
- `01_stream/plot_stream.py` - Python plotting script
- `01_stream/stream.pdf` - Plot showing bandwidth vs working set size for all 4 kernels
- `01_stream/reasoning.txt` - Explanation of design choices

**Key Features:**
- Logarithmic X-axis to show cache hierarchy effects
- All 4 kernels (COPY, SCALE, ADD, TRIAD) on single plot
- Cache boundary markers (L1D, L2, L3) to identify performance regions
- Clear visualization of bandwidth degradation through cache levels

---

### Exercise 5.2: Noise and Uncertainties (6 points)
**Files Created:**
- `02_stream_variance/plot_stream_variance.py` - Python plotting script
- `02_stream_variance/stream_variance.pdf` - Plot with mean ± standard deviation
- `02_stream_variance/reasoning.txt` - Explanation of statistical choices

**Key Features:**
- Processes 8 runs per kernel to calculate statistics
- Mean values plotted as lines with markers
- Standard deviation shown as shaded regions (±1σ)
- Demonstrates run-to-run variability and measurement reproducibility

---

### Exercise 5.3: Compiler Dependence (4 points)
**Files Created:**
- `03_stream_compiler/plot_stream_compiler.py` - Python plotting script
- `03_stream_compiler/stream_compiler.pdf` - 2×2 grid comparing 4 compilers
- `03_stream_compiler/reasoning.txt` - Explanation of presentation strategy

**Key Features:**
- Compares 4 compiler configurations: GCC 12/13 and Clang 16/18
- Separate subplot for each kernel to avoid clutter
- Mean values with variance bands for each compiler
- Enables easy comparison of compiler impact on memory bandwidth

---

### Exercise 5.4: SQMM Benchmark (4 points)
**Files Created:**
- `04_sqmm/plot_sqmm.py` - Python plotting script
- `04_sqmm/sqmm_perf.pdf` - Side-by-side comparison of implementations
- `04_sqmm/reasoning.txt` - Explanation of visualization choices

**Key Features:**
- Two subplots: standard (ijk) vs cache-optimized (ikj) implementations
- Shows all 4 optimization levels (-O0, -O1, -O2, -O3) per implementation
- Performance in Gflop/s vs working set size in KiB
- Reveals dramatic impact of compiler optimization and loop reordering

---

### Exercise 5.5: Time to Solution and Scaling (6 BONUS points)
**Files Created:**
- `05b_time_to_solution/plot_time_to_solution.py` - Python plotting script
- `05b_time_to_solution/time_to_solution.pdf` - Combined 3-panel plot
- `05b_time_to_solution/time_to_solution_tts.pdf` - Individual plot #1
- `05b_time_to_solution/time_to_solution_speedup.pdf` - Individual plot #2
- `05b_time_to_solution/time_to_solution_efficiency.pdf` - Individual plot #3
- `05b_time_to_solution/reasoning.txt` - Detailed analysis of scaling behavior

**Key Features:**
- Three complementary views of parallel scaling:
  1. Time to solution vs GPU count (with error bars)
  2. Speedup vs GPU count (with ideal scaling reference)
  3. Parallel efficiency vs GPU count
- Error propagation for speedup and efficiency metrics
- Reveals strong scaling up to 8-16 GPUs, with saturation beyond 16
- 40 measurements per GPU count provide robust statistics

---

## Technical Implementation

**Language:** Python 3 with NumPy and Matplotlib

**Key Design Principles:**
1. **Appropriate scaling:** Logarithmic for multi-magnitude ranges, linear for modest ranges
2. **Statistical rigor:** Mean values with standard deviation for uncertainty quantification
3. **Visual clarity:** Distinct colors, markers, and layouts to convey complex data
4. **Contextual information:** Cache boundaries, ideal scaling lines, and region labels
5. **Comprehensive documentation:** Each reasoning.txt explains the rationale for design choices

**Common Features Across All Plots:**
- Professional styling with clear labels and units
- Grid lines for value readability
- Legends for data series identification
- High-resolution PDF output (300 DPI)
- Reproducible scripts that can be re-run if data changes

---

## Summary Statistics

**Total Points:** 20 + 6 bonus = 26 points possible
**Exercises Completed:** 5/5 (100%)
**Files Generated:** 18 total (5 plot scripts, 8+ PDFs, 5 reasoning files)

All requirements from instructions_05_plotting.pdf have been fulfilled.
