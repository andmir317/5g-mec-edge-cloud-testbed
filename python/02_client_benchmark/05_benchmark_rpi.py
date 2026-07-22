import argparse
import csv
import time
from datetime import datetime
from pathlib import Path

import requests


API_URL = "http://192.168.1.116:8000/predict"


parser = argparse.ArgumentParser(
    description="Repeated benchmark of the AWS EC2 MEC server"
)

parser.add_argument(
    "image",
    help="Path to the image",
)

parser.add_argument(
    "--requests",
    type=int,
    default=10,
    help="Number of measurements, default: 10",
)

args = parser.parse_args()

image_path = Path(args.image)

if not image_path.is_file():
    raise SystemExit(f"Image does not exist: {image_path}")

if args.requests < 1:
    raise SystemExit("The number of requests must be at least 1.")


image_data = image_path.read_bytes()

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

csv_path = Path("results") / f"mec_results_{timestamp}.csv"

fieldnames = [
    "measurement",
    "filename",
    "file_size_bytes",
    "prediction",
    "confidence",
    "preprocessing_time_ms",
    "inference_time_ms",
    "total_server_time_ms",
    "total_request_time_ms",
    "estimated_network_client_time_ms",
    "cpu_usage_percent",
    "process_ram_mb",
    "system_ram_percent",
    "temperature_c",
]


session = requests.Session()

print("Warming up the model...")

warmup_response = session.post(
    API_URL,
    files={
        "file": (
            image_path.name,
            image_data,
            "application/octet-stream",
        )
    },
    timeout=120,
)

warmup_response.raise_for_status()

print("Starting measurements...")


with csv_path.open(
    "w",
    newline="",
    encoding="utf-8",
) as csv_file:

    writer = csv.DictWriter(
        csv_file,
        fieldnames=fieldnames,
    )

    writer.writeheader()

    for measurement in range(1, args.requests + 1):

        request_start = time.perf_counter()

        response = session.post(
            API_URL,
            files={
                "file": (
                    image_path.name,
                    image_data,
                    "application/octet-stream",
                )
            },
            timeout=120,
        )

        total_request_time_ms = (
            time.perf_counter() - request_start
        ) * 1000

        response.raise_for_status()

        result = response.json()
        metrics = result["metrics"]
        first_prediction = result["predictions"][0]

        estimated_network_client_time_ms = max(
            total_request_time_ms
            - metrics["total_server_time_ms"],
            0,
        )

        writer.writerow(
            {
                "measurement": measurement,
                "filename": result["filename"],
                "file_size_bytes": result["file_size_bytes"],
                "prediction": first_prediction["class"],
                "confidence": first_prediction["confidence"],
                "preprocessing_time_ms":
                    metrics["preprocessing_time_ms"],
                "inference_time_ms":
                    metrics["inference_time_ms"],
                "total_server_time_ms":
                    metrics["total_server_time_ms"],
                "total_request_time_ms":
                    round(total_request_time_ms, 2),
                "estimated_network_client_time_ms":
                    round(estimated_network_client_time_ms, 2),
                "cpu_usage_percent":
                    metrics["cpu_usage_percent"],
                "process_ram_mb":
                    metrics["process_ram_mb"],
                "system_ram_percent":
                    metrics["system_ram_percent"],
                "temperature_c":
                    metrics["temperature_c"],
            }
        )

        print(
            f"Measurement {measurement}/{args.requests}: "
            f"{total_request_time_ms:.2f} ms"
        )


print(f"\nResults were saved to: {csv_path}")
