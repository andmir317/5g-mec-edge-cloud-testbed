from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


base = Path.home() / "mec-results"
paired_path = base / "health-tests-paired-results.csv"
output_path = base / "health-total-difference-distribution.png"

paired = pd.read_csv(paired_path)
differences = paired["total_diff_5g_minus_lan_ms"]
mean_diff = differences.mean()
median_diff = differences.median()

plt.figure(figsize=(11, 6.5))
plt.hist(differences, bins=20, edgecolor="black")
plt.axvline(0, label="Zero difference")
plt.axvline(
    mean_diff,
    linestyle="--",
    label=f"Mean: {mean_diff:.3f} ms",
)
plt.axvline(
    median_diff,
    linestyle=":",
    label=f"Median: {median_diff:.3f} ms",
)
plt.title("Distribution of paired total-time differences")
plt.xlabel("Difference 5G − LAN (ms)")
plt.ylabel("Number of measurements")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print(f"Chart saved: {output_path}")
