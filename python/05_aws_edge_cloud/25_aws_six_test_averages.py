"""Calculate averages for six AWS tests.

Covers three image sizes, both directly and through the UE namespace.
"""

import csv
import statistics
from pathlib import Path

results = Path.home() / "mec-client/results"

files = [
    ("224", "direct", results / "aws_direct_image224_20260722_121249.csv"),
    ("224", "5G", results / "aws_fiveg_image224_20260722_121345.csv"),
    ("640", "direct", results / "aws_direct_image640_20260722_121515.csv"),
    ("640", "5G", results / "aws_fiveg_image640_20260722_121606.csv"),
    ("1280", "direct", results / "aws_direct_image1280_20260722_121705.csv"),
    ("1280", "5G", results / "aws_fiveg_image1280_20260722_121807.csv"),
]

for image, path_name, path in files:
    with path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    request = statistics.mean(float(row["total_request_time_ms"]) for row in rows)
    server = statistics.mean(float(row["total_server_time_ms"]) for row in rows)
    network = statistics.mean(
        float(row["estimated_network_client_time_ms"]) for row in rows
    )
    inference = statistics.mean(float(row["inference_time_ms"]) for row in rows)

    print(
        f"image_{image:>4} | {path_name:<8} | "
        f"request {request:7.2f} ms | "
        f"server {server:7.2f} ms | "
        f"network {network:7.2f} ms | "
        f"inference {inference:7.2f} ms"
    )
