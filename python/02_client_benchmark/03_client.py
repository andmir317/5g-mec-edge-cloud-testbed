import argparse
import json
import time
from pathlib import Path

import requests


API_URL = "http://192.168.1.116:8000/predict"


parser = argparse.ArgumentParser(
    description="Send an image to the Raspberry Pi MEC server"
)

parser.add_argument(
    "image",
    help="Path to the image sent to the server",
)

args = parser.parse_args()

image_path = Path(args.image)

if not image_path.is_file():
    raise SystemExit(f"Image does not exist: {image_path}")


with image_path.open("rb") as image_file:
    files = {
        "file": (
            image_path.name,
            image_file,
            "application/octet-stream",
        )
    }

    request_start = time.perf_counter()

    response = requests.post(
        API_URL,
        files=files,
        timeout=120,
    )

    total_request_time_ms = (
        time.perf_counter() - request_start
    ) * 1000


response.raise_for_status()

result = response.json()

server_time_ms = result.get(
    "metrics",
    {},
).get("total_server_time_ms")

estimated_network_time_ms = None

if server_time_ms is not None:
    estimated_network_time_ms = max(
        total_request_time_ms - server_time_ms,
        0,
    )


print(json.dumps(result, indent=2, ensure_ascii=False))

print(
    f"\nTotal request time: "
    f"{total_request_time_ms:.2f} ms"
)

if estimated_network_time_ms is not None:
    print(
        f"Estimated network and client time: "
        f"{estimated_network_time_ms:.2f} ms"
    )
