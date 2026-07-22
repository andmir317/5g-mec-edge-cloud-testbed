from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


base = Path.home() / "mec-results"
paired_path = base / "health-tests-paired-results.csv"
output_path = base / "health-paired-differences.png"

paired = pd.read_csv(paired_path)
connect_diff = paired["connect_diff_5g_minus_lan_ms"]
total_diff = paired["total_diff_5g_minus_lan_ms"]
runs = paired["run"]

fig, axes = plt.subplots(2, 1, figsize=(15, 10), sharex=True)
fig.suptitle("Additional 5G MEC path time relative to LAN")

axes[0].plot(runs, connect_diff, marker="o", markersize=4)
axes[0].axhline(0)
axes[0].axhline(connect_diff.mean(), linestyle="--")
axes[0].set_title(
    "Paired connection-time difference — "
    f"mean {connect_diff.mean():.3f} ms"
)
axes[0].set_ylabel("5G − LAN (ms)")
axes[0].grid(alpha=0.3)

axes[1].plot(runs, total_diff, marker="o", markersize=4)
axes[1].axhline(0)
axes[1].axhline(total_diff.mean(), linestyle="--")
axes[1].set_title(
    "Paired total-time difference — "
    f"mean {total_diff.mean():.3f} ms"
)
axes[1].set_xlabel("Paired measurement number")
axes[1].set_ylabel("5G − LAN (ms)")
axes[1].grid(alpha=0.3)

fig.tight_layout()
fig.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close(fig)

print(f"Chart saved: {output_path}")
