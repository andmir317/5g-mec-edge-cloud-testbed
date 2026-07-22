import csv
import os
import matplotlib.pyplot as plt


csv_path = os.path.expanduser("~/mec-results/e2e-summary.csv")
out = os.path.expanduser("~/mec-results/server-vs-network-time.png")

with open(csv_path, encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

rows.sort(key=lambda row: float(row["file_size_bytes"]))

labels = [row["filename"] for row in rows]
server = [float(row["server_ms"]) for row in rows]
network = [float(row["transfer_overhead_ms"]) for row in rows]
positions = range(len(rows))

plt.figure(figsize=(12, 8))
plt.barh(
    positions,
    server,
    label="MEC server processing",
)
plt.barh(
    positions,
    network,
    left=server,
    label="Transfer and network overhead",
)
plt.yticks(list(positions), labels)
plt.xlabel("Time (ms)")
plt.ylabel("Test image")
plt.title("End-to-end time composition in the 5G MEC system")
plt.legend()
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig(out, dpi=300)
plt.close()

print(out)
