import csv
import json
from pathlib import Path


base = Path.home() / "mec-results"
lan_dir = base / "repeated-tests" / "lan"
fiveg_dir = base / "repeated-tests" / "fiveg"
output_path = base / "repeated-tests-summary.csv"


def read_timing(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def load_run(directory, run):
    stem = f"run-{run:02d}"
    response = json.loads(
        (directory / f"{stem}-response.json").read_text(
            encoding="utf-8"
        )
    )
    timing = read_timing(directory / f"{stem}-timing.txt")

    end_to_end_ms = float(timing["total_time_s"]) * 1000
    server_ms = float(response["metrics"]["total_server_time_ms"])

    return {
        "end_to_end_ms": end_to_end_ms,
        "server_ms": server_ms,
        "transfer_ms": end_to_end_ms - server_ms,
    }


fieldnames = [
    "run",
    "lan_end_to_end_ms",
    "fiveg_end_to_end_ms",
    "lan_server_ms",
    "fiveg_server_ms",
    "lan_transfer_ms",
    "fiveg_transfer_ms",
    "additional_5g_overhead_ms",
]

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for run in range(1, 11):
        lan = load_run(lan_dir, run)
        fiveg = load_run(fiveg_dir, run)

        writer.writerow({
            "run": run,
            "lan_end_to_end_ms": round(lan["end_to_end_ms"], 2),
            "fiveg_end_to_end_ms": round(fiveg["end_to_end_ms"], 2),
            "lan_server_ms": round(lan["server_ms"], 2),
            "fiveg_server_ms": round(fiveg["server_ms"], 2),
            "lan_transfer_ms": round(lan["transfer_ms"], 2),
            "fiveg_transfer_ms": round(fiveg["transfer_ms"], 2),
            "additional_5g_overhead_ms": round(
                fiveg["transfer_ms"] - lan["transfer_ms"],
                2,
            ),
        })

print(f"Saved: {output_path}")
