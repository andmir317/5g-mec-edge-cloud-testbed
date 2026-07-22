import argparse
import csv
from pathlib import Path
from statistics import mean

import matplotlib.pyplot as plt


parser = argparse.ArgumentParser(
    description="Create charts from MEC benchmark results"
)

parser.add_argument(
    "csv_files",
    nargs="+",
    help="CSV files to compare",
)

args = parser.parse_args()

results = []


for csv_name in args.csv_files:
    csv_path = Path(csv_name)

    if not csv_path.is_file():
        print(f"File does not exist: {csv_path}")
        continue

    with csv_path.open(
        "r",
        encoding="utf-8",
        newline="",
    ) as csv_file:
        rows = list(csv.DictReader(csv_file))

    if not rows:
        continue

    results.append(
        {
            "filename": rows[0]["filename"],
            "file_size_kb": (
                int(rows[0]["file_size_bytes"]) / 1024
            ),
            "total_time": mean(
                float(row["total_request_time_ms"])
                for row in rows
            ),
            "server_time": mean(
                float(row["total_server_time_ms"])
                for row in rows
            ),
            "network_time": mean(
                float(
                    row[
                        "estimated_network_client_time_ms"
                    ]
                )
                for row in rows
            ),
            "inference_time": mean(
                float(row["inference_time_ms"])
                for row in rows
            ),
        }
    )


if not results:
    raise SystemExit("No valid results were found.")


results.sort(
    key=lambda result: result["file_size_kb"]
)

output_directory = Path("results/graphs")
output_directory.mkdir(
    parents=True,
    exist_ok=True,
)

labels = [
    result["filename"]
    for result in results
]

positions = list(range(len(results)))

bar_width = 0.25


plt.figure(figsize=(10, 6))

plt.bar(
    [position - bar_width for position in positions],
    [result["total_time"] for result in results],
    width=bar_width,
    label="Total time",
)

plt.bar(
    positions,
    [result["server_time"] for result in results],
    width=bar_width,
    label="Server time",
)

plt.bar(
    [position + bar_width for position in positions],
    [result["network_time"] for result in results],
    width=bar_width,
    label="Network and client time",
)

plt.xticks(
    positions,
    labels,
)

plt.ylabel("Time (ms)")
plt.xlabel("Test image")
plt.title("Processing-time comparison")
plt.legend()
plt.tight_layout()

latency_path = (
    output_directory
    / "latency_comparison.png"
)

plt.savefig(
    latency_path,
    dpi=300,
)

plt.close()


plt.figure(figsize=(9, 6))

plt.bar(
    labels,
    [
        result["inference_time"]
        for result in results
    ],
)

plt.ylabel("Time (ms)")
plt.xlabel("Test image")
plt.title("Mean AI inference time")
plt.tight_layout()

inference_path = (
    output_directory
    / "inference_comparison.png"
)

plt.savefig(
    inference_path,
    dpi=300,
)

plt.close()


plt.figure(figsize=(9, 6))

plt.plot(
    [
        result["file_size_kb"]
        for result in results
    ],
    [
        result["total_time"]
        for result in results
    ],
    marker="o",
)

plt.ylabel("Mean total time (ms)")
plt.xlabel("Image size (KB)")
plt.title("Effect of image size on latency")
plt.grid(True)
plt.tight_layout()

file_size_path = (
    output_directory
    / "file_size_vs_latency.png"
)

plt.savefig(
    file_size_path,
    dpi=300,
)

plt.close()


print(f"Chart saved: {latency_path}")
print(f"Chart saved: {inference_path}")
print(f"Chart saved: {file_size_path}")
