"""Combine Raspberry Pi and AWS 5G results into the final summary CSV."""

import csv
import statistics
from pathlib import Path

source = Path.home() / "mec-client/results"
output_dir = Path.home() / "mec-results/aws-edge-cloud"
output_dir.mkdir(parents=True, exist_ok=True)
output_file = output_dir / "edge_cloud_fiveg_summary.csv"

tests = [
    (
        "224",
        source / "rpi_fiveg_image224_20260722_122252.csv",
        source / "aws_fiveg_image224_20260722_121345.csv",
    ),
    (
        "640",
        source / "rpi_fiveg_image640_20260722_122341.csv",
        source / "aws_fiveg_image640_20260722_121606.csv",
    ),
    (
        "1280",
        source / "rpi_fiveg_image1280_20260722_122436.csv",
        source / "aws_fiveg_image1280_20260722_121807.csv",
    ),
]


def averages(path: Path) -> dict[str, float]:
    with path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    fields = [
        "file_size_bytes",
        "total_request_time_ms",
        "total_server_time_ms",
        "estimated_network_client_time_ms",
        "inference_time_ms",
    ]

    return {
        field: statistics.mean(float(row[field]) for row in rows)
        for field in fields
    }


with output_file.open("w", newline="", encoding="utf-8") as file:
    fieldnames = [
        "image",
        "file_size_bytes",
        "rpi_total_ms",
        "aws_total_ms",
        "aws_minus_rpi_total_ms",
        "rpi_server_ms",
        "aws_server_ms",
        "rpi_network_ms",
        "aws_network_ms",
        "rpi_inference_ms",
        "aws_inference_ms",
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for image, rpi_file, aws_file in tests:
        rpi = averages(rpi_file)
        aws = averages(aws_file)

        writer.writerow(
            {
                "image": f"image_{image}.jpg",
                "file_size_bytes": round(rpi["file_size_bytes"]),
                "rpi_total_ms": round(rpi["total_request_time_ms"], 2),
                "aws_total_ms": round(aws["total_request_time_ms"], 2),
                "aws_minus_rpi_total_ms": round(
                    aws["total_request_time_ms"] - rpi["total_request_time_ms"],
                    2,
                ),
                "rpi_server_ms": round(rpi["total_server_time_ms"], 2),
                "aws_server_ms": round(aws["total_server_time_ms"], 2),
                "rpi_network_ms": round(
                    rpi["estimated_network_client_time_ms"], 2
                ),
                "aws_network_ms": round(
                    aws["estimated_network_client_time_ms"], 2
                ),
                "rpi_inference_ms": round(rpi["inference_time_ms"], 2),
                "aws_inference_ms": round(aws["inference_time_ms"], 2),
            }
        )

print(f"Saved: {output_file}")
