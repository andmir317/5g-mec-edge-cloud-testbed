import csv
import os


paths = {
    "LAN": os.path.expanduser(
        "~/mec-results/health-tests/lan/health.csv"
    ),
    "5G": os.path.expanduser(
        "~/mec-results/health-tests/fiveg/health.csv"
    ),
}

for name, path in paths.items():
    with open(path, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    successful = sum(row["http_code"] == "200" for row in rows)
    print(f"{name}: HTTP 200 = {successful}/{len(rows)}")
