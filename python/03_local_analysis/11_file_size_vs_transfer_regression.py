import csv
import os
import numpy as np
import matplotlib.pyplot as plt


csv_path = os.path.expanduser("~/mec-results/e2e-summary.csv")
out = os.path.expanduser(
    "~/mec-results/file-size-vs-transfer-regression.png"
)

with open(csv_path, encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

x = np.array([
    float(row["file_size_bytes"]) / 1048576
    for row in rows
])
y = np.array([
    float(row["transfer_overhead_ms"])
    for row in rows
])

slope, intercept = np.polyfit(x, y, 1)
trend = slope * x + intercept
r_squared = 1 - (
    np.sum((y - trend) ** 2)
    / np.sum((y - np.mean(y)) ** 2)
)

order = np.argsort(x)

plt.figure(figsize=(9, 6))
plt.scatter(x, y, label="Measured values")
plt.plot(
    x[order],
    trend[order],
    label=f"Linear trend (R² = {r_squared:.3f})",
)
plt.xlabel("Image size (MiB)")
plt.ylabel("Transfer time and network overhead (ms)")
plt.title("Effect of image size on transfer time through 5G MEC")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(out, dpi=300)
plt.close()

print(f"Chart: {out}")
print(f"R²: {r_squared:.3f}")
print(f"Slope: {slope:.2f} ms/MiB")
