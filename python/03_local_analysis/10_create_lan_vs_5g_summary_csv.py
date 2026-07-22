import csv
import json
from pathlib import Path


base = Path.home() / "mec-results"
lan_dir = base / "lan-baseline"
fiveg_dir = base / "e2e"
output_path = base / "lan-vs-5g-summary.csv"


def read_timing(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def load_directory(directory):
    data = {}
    for response_path in sorted(directory.glob("*-response.json")):
        prefix = response_path.name.removesuffix("-response.json")
        timing_path = directory / f"{prefix}-timing.txt"

        response = json.loads(response_path.read_text(encoding="utf-8"))
        timing = read_timing(timing_path)

        end_to_end_ms = float(timing["total_time_s"]) * 1000
        server_ms = float(response["metrics"]["total_server_time_ms"])

        data[response["filename"]] = {
            "file_size_bytes": int(response["file_size_bytes"]),
            "end_to_end_ms": end_to_end_ms,
            "server_ms": server_ms,
            "transfer_ms": end_to_end_ms - server_ms,
        }

    return data


lan = load_directory(lan_dir)
fiveg = load_directory(fiveg_dir)

if set(lan) != set(fiveg):
    raise ValueError("The LAN and 5G datasets do not contain the same test images.")

fieldnames = [
    "filename",
    "file_size_bytes",
    "lan_end_to_end_ms",
    "fiveg_end_to_end_ms",
    "lan_server_ms",
    "fiveg_server_ms",
    "lan_transfer_overhead_ms",
    "fiveg_transfer_overhead_ms",
    "additional_5g_overhead_ms",
]

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for filename in sorted(lan):
        lan_row = lan[filename]
        fiveg_row = fiveg[filename]

        writer.writerow({
            "filename": filename,
            "file_size_bytes": lan_row["file_size_bytes"],
            "lan_end_to_end_ms": round(lan_row["end_to_end_ms"], 2),
            "fiveg_end_to_end_ms": round(fiveg_row["end_to_end_ms"], 2),
            "lan_server_ms": round(lan_row["server_ms"], 2),
            "fiveg_server_ms": round(fiveg_row["server_ms"], 2),
            "lan_transfer_overhead_ms": round(lan_row["transfer_ms"], 2),
            "fiveg_transfer_overhead_ms": round(fiveg_row["transfer_ms"], 2),
            "additional_5g_overhead_ms": round(
                fiveg_row["transfer_ms"] - lan_row["transfer_ms"],
                2,
            ),
        })

print(f"Saved: {output_path}")
