import argparse
import csv
from pathlib import Path
from statistics import mean, median


parser = argparse.ArgumentParser(
    description="Analyze MEC benchmark results"
)

parser.add_argument(
    "csv_file",
    help="Path to the CSV results file",
)

args = parser.parse_args()

csv_path = Path(args.csv_file)

if not csv_path.is_file():
    raise SystemExit(f"CSV file does not exist: {csv_path}")


metrics = {
    "preprocessing_time_ms": "Image preprocessing",
    "inference_time_ms": "AI inference",
    "total_server_time_ms": "Server processing",
    "total_request_time_ms": "Total request time",
    "estimated_network_client_time_ms": "Network and client time",
    "cpu_usage_percent": "CPU",
    "process_ram_mb": "RAM procesa",
    "system_ram_percent": "Total RAM usage",
    "temperature_c": "Temperature",
}


results = {
    metric: []
    for metric in metrics
}


with csv_path.open(
    "r",
    encoding="utf-8",
    newline="",
) as csv_file:

    reader = csv.DictReader(csv_file)

    for row in reader:
        for metric in metrics:
            value = row.get(metric)

            if value not in (None, ""):
                results[metric].append(float(value))


print(f"\nAnalyzing file: {csv_path}")
print(f"Number of measurements: {len(results['inference_time_ms'])}\n")


for metric, description in metrics.items():
    values = results[metric]

    if not values:
        continue

    print(description)
    print(f"  Mean:  {mean(values):.2f}")
    print(f"  Median: {median(values):.2f}")
    print(f"  Minimum: {min(values):.2f}")
    print(f"  Maximum: {max(values):.2f}")
    print()
