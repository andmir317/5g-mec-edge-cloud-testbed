"""Controlled Raspberry Pi edge and AWS cloud comparison through the UE namespace."""

import csv
import statistics
from pathlib import Path

results = Path.home() / "mec-client/results"

tests = [
    (
        "224",
        results / "rpi_fiveg_image224_20260722_122252.csv",
        results / "aws_fiveg_image224_20260722_121345.csv",
    ),
    (
        "640",
        results / "rpi_fiveg_image640_20260722_122341.csv",
        results / "aws_fiveg_image640_20260722_121606.csv",
    ),
    (
        "1280",
        results / "rpi_fiveg_image1280_20260722_122436.csv",
        results / "aws_fiveg_image1280_20260722_121807.csv",
    ),
]


def mean_value(path: Path, field: str) -> float:
    with path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    return statistics.mean(float(row[field]) for row in rows)


for image, rpi_file, aws_file in tests:
    rpi_total = mean_value(rpi_file, "total_request_time_ms")
    aws_total = mean_value(aws_file, "total_request_time_ms")
    rpi_server = mean_value(rpi_file, "total_server_time_ms")
    aws_server = mean_value(aws_file, "total_server_time_ms")
    rpi_inference = mean_value(rpi_file, "inference_time_ms")
    aws_inference = mean_value(aws_file, "inference_time_ms")

    print(f"\nimage_{image}.jpg")
    print(f"  RPi total:       {rpi_total:.2f} ms")
    print(f"  AWS total:       {aws_total:.2f} ms")
    print(f"  AWS - RPi:        {aws_total - rpi_total:+.2f} ms")
    print(f"  RPi server:       {rpi_server:.2f} ms")
    print(f"  AWS server:       {aws_server:.2f} ms")
    print(f"  RPi inference:  {rpi_inference:.2f} ms")
    print(f"  AWS inference:  {aws_inference:.2f} ms")
