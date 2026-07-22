"""Chart of total time for the Raspberry Pi edge and AWS cloud paths through the UE namespace."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

csv_path = (
    Path.home() / "mec-results/aws-edge-cloud/edge_cloud_fiveg_summary.csv"
)
output_path = (
    Path.home() / "mec-results/aws-edge-cloud/edge_cloud_total_latency.png"
)

with csv_path.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

labels = [
    row["image"].replace("image_", "").replace(".jpg", " px")
    for row in rows
]
rpi_values = [float(row["rpi_total_ms"]) for row in rows]
aws_values = [float(row["aws_total_ms"]) for row in rows]

x = np.arange(len(labels))
width = 0.36

fig, ax = plt.subplots(figsize=(9, 5.5))
rpi_bars = ax.bar(
    x - width / 2,
    rpi_values,
    width,
    label="Raspberry Pi 5 edge",
)
aws_bars = ax.bar(
    x + width / 2,
    aws_values,
    width,
    label="AWS EC2 t3.small cloud",
)

ax.set_title("Total request time through the 5G UE namespace")
ax.set_xlabel("Test image size")
ax.set_ylabel("Mean time (ms)")
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.bar_label(rpi_bars, fmt="%.2f", padding=3)
ax.bar_label(aws_bars, fmt="%.2f", padding=3)

fig.tight_layout()
fig.savefig(output_path, dpi=200)
plt.close(fig)

print(f"Chart saved: {output_path}")
