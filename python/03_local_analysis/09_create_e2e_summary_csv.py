import csv
import json
from pathlib import Path


base = Path.home() / "mec-results"
input_dir = base / "e2e"
output_path = base / "e2e-summary.csv"


def read_timing(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


fieldnames = [
    "filename",
    "top1_class",
    "confidence",
    "file_size_bytes",
    "connect_ms",
    "end_to_end_ms",
    "server_ms",
    "transfer_overhead_ms",
    "uploaded_bytes",
    "http_code",
]

rows = []

for response_path in sorted(input_dir.glob("*-response.json")):
    prefix = response_path.name.removesuffix("-response.json")
    timing_path = input_dir / f"{prefix}-timing.txt"

    if not timing_path.is_file():
        raise FileNotFoundError(f"Missing timing file: {timing_path}")

    response = json.loads(response_path.read_text(encoding="utf-8"))
    timing = read_timing(timing_path)

    server_ms = float(response["metrics"]["total_server_time_ms"])
    end_to_end_ms = float(timing["total_time_s"]) * 1000
    top1 = response["predictions"][0]

    rows.append({
        "filename": response["filename"],
        "top1_class": top1["class"],
        "confidence": top1["confidence"],
        "file_size_bytes": response["file_size_bytes"],
        "connect_ms": round(float(timing["connection_time_s"]) * 1000, 2),
        "end_to_end_ms": round(end_to_end_ms, 2),
        "server_ms": round(server_ms, 2),
        "transfer_overhead_ms": round(end_to_end_ms - server_ms, 2),
        "uploaded_bytes": int(timing["uploaded_bytes"]),
        "http_code": int(timing["http_code"]),
    })

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved: {output_path}")
print(f"Number of measurements: {len(rows)}")
