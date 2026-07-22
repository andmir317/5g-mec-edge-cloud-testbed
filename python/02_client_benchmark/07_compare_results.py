import argparse
import csv
from pathlib import Path
from statistics import mean, median


parser = argparse.ArgumentParser(
    description="Compare multiple MEC benchmark files"
)

parser.add_argument(
    "csv_files",
    nargs="+",
    help="CSV files to compare",
)

args = parser.parse_args()

comparisons = []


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
        print(f"File is empty: {csv_path}")
        continue

    total_times = [
        float(row["total_request_time_ms"])
        for row in rows
    ]

    server_times = [
        float(row["total_server_time_ms"])
        for row in rows
    ]

    inference_times = [
        float(row["inference_time_ms"])
        for row in rows
    ]

    network_times = [
        float(row["estimated_network_client_time_ms"])
        for row in rows
    ]

    comparisons.append(
        {
            "filename": rows[0]["filename"],
            "file_size_bytes": int(
                rows[0]["file_size_bytes"]
            ),
            "measurements": len(rows),
            "average_total_ms": mean(total_times),
            "median_total_ms": median(total_times),
            "average_server_ms": mean(server_times),
            "average_inference_ms": mean(inference_times),
            "average_network_ms": mean(network_times),
        }
    )


comparisons.sort(
    key=lambda result: result["file_size_bytes"]
)


print("\nMEC benchmark comparison\n")

for result in comparisons:
    print(f"Image: {result['filename']}")
    print(
        f"  Size: "
        f"{result['file_size_bytes']} bytes"
    )
    print(
        f"  Number of measurements: "
        f"{result['measurements']}"
    )
    print(
        f"  Mean total time: "
        f"{result['average_total_ms']:.2f} ms"
    )
    print(
        f"  Median total time: "
        f"{result['median_total_ms']:.2f} ms"
    )
    print(
        f"  Mean server time: "
        f"{result['average_server_ms']:.2f} ms"
    )
    print(
        f"  Mean AI inference time: "
        f"{result['average_inference_ms']:.2f} ms"
    )
    print(
        f"  Mean network and client time: "
        f"{result['average_network_ms']:.2f} ms"
    )
    print()
