"""Averages for the first AWS measurements of image_224.jpg.

Compares the direct local-computer-to-AWS path with the path through the UE namespace.
"""

import csv
import statistics
from pathlib import Path

files = {
    "AWS direct": Path.home()
    / "mec-client/results/aws_direct_image224_20260722_121249.csv",
    "AWS through 5G": Path.home()
    / "mec-client/results/aws_fiveg_image224_20260722_121345.csv",
}

fields = [
    "total_request_time_ms",
    "total_server_time_ms",
    "estimated_network_client_time_ms",
    "inference_time_ms",
]

for name, path in files.items():
    with path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    print(f"\n{name}: {len(rows)}/{len(rows)} measurements")
    for field in fields:
        values = [float(row[field]) for row in rows]
        print(f"  {field}: {statistics.mean(values):.2f} ms")
