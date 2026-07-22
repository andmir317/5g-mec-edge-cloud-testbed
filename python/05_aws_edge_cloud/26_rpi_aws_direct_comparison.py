"""Compare the earlier direct Raspberry Pi and direct AWS measurements.

This comparison is not fully controlled because the network paths differ.
"""

import csv
import statistics
from pathlib import Path

results = Path.home() / "mec-client/results"

tests = [
    (
        "224",
        results / "mec_results_20260719_213013.csv",
        results / "aws_direct_image224_20260722_121249.csv",
    ),
    (
        "640",
        results / "mec_results_20260719_213119.csv",
        results / "aws_direct_image640_20260722_121515.csv",
    ),
    (
        "1280",
        results / "mec_results_20260719_213207.csv",
        results / "aws_direct_image1280_20260722_121705.csv",
    ),
]


def average(path: Path, field: str) -> float:
    with path.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    return statistics.mean(float(row[field]) for row in rows)


for image, pi_file, aws_file in tests:
    pi_total = average(pi_file, "total_request_time_ms")
    aws_total = average(aws_file, "total_request_time_ms")
    pi_inference = average(pi_file, "inference_time_ms")
    aws_inference = average(aws_file, "inference_time_ms")

    print(
        f"image_{image}: "
        f"RPi total={pi_total:.2f} ms, "
        f"AWS total={aws_total:.2f} ms, "
        f"difference AWS-RPi={aws_total - pi_total:+.2f} ms | "
        f"RPi inference={pi_inference:.2f} ms, "
        f"AWS inference={aws_inference:.2f} ms"
    )
