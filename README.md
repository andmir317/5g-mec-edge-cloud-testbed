# 5G MEC Edge–Cloud Testbed

A reproducible 5G Standalone (SA) and Multi-access Edge Computing (MEC) testbed that integrates **Open5GS**, **UERANSIM**, a **Raspberry Pi 5 edge server**, **FastAPI**, **TensorFlow MobileNetV2**, and a remote **AWS EC2 cloud** scenario.

The project demonstrates the complete application path:

```text
UERANSIM UE (`ue-ns`, `uesimtun0`)
        ↓
UERANSIM gNB
        ↓
Open5GS 5G Core / UPF
        ├── Raspberry Pi 5 edge server
        └── AWS EC2 t3.small cloud server
```

## Key result

AWS EC2 executed MobileNetV2 inference approximately **10–12 ms faster**, but the Raspberry Pi 5 edge path achieved lower total request latency for all three test images.

| Image | RPi total | AWS total | AWS − RPi | RPi inference | AWS inference |
|---|---:|---:|---:|---:|---:|
| `image_224.jpg` | 125.21 ms | 159.61 ms | +34.40 ms | 111.01 ms | 99.51 ms |
| `image_640.jpg` | 134.05 ms | 167.55 ms | +33.50 ms | 109.60 ms | 97.25 ms |
| `image_1280.jpg` | 154.99 ms | 215.23 ms | +60.24 ms | 108.36 ms | 98.50 ms |

![Total request latency](results/aws-edge-cloud/edge_cloud_total_latency.png)

## Repository structure

```text
python/
├── 01_server/                 # FastAPI and MobileNetV2 server applications
├── 02_client_benchmark/       # Client, image preparation, and benchmarks
├── 03_local_analysis/         # Local E2E, LAN, and 5G analysis
├── 04_health_analysis/        # 100 paired /health measurements
└── 05_aws_edge_cloud/         # AWS checks and edge–cloud comparison

config/ueransim/               # Sanitized UE and gNB configuration examples
results/local/                 # Local raw data, summaries, and charts
results/aws-edge-cloud/        # Raspberry Pi–AWS CSV results and charts
docs/                          # Architecture, methodology, and reproducibility
requirements/                  # Separate Python dependency files
```

The repository contains **31 confirmed Python programs**, arranged in the order in which they were used. See [CODE_ORDER.md](CODE_ORDER.md).

## Experimental environment

- Ubuntu 24.04
- Open5GS 5G Core
- UERANSIM v3.3.0 UE and gNB
- PLMN `999/70`, TAC `1`, S-NSSAI `sst: 1`
- UE network namespace `ue-ns`
- UE TUN interface `uesimtun0`, IP address `10.45.0.3`
- Raspberry Pi 5 edge server on port `8000`
- FastAPI endpoints: `/`, `/health`, and `/predict`
- TensorFlow 2.21.0 and MobileNetV2
- AWS EC2 `t3.small`, Ubuntu 24.04, 8 GiB gp3

## Quick start

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
```

### 2. Install server dependencies

```bash
python -m pip install -r requirements/server.txt
```

### 3. Start the server application

From the repository root:

```bash
export MEC_DEVICE_NAME="Raspberry Pi 5"  # Use "AWS EC2 t3.small" in the cloud scenario.

uvicorn --app-dir python/01_server 02_main_fastapi_metrics:app \
  --host 0.0.0.0 \
  --port 8000
```

### 4. Install client and analysis dependencies

```bash
python -m pip install -r requirements/analysis.txt
```

The files `03_client.py`, `05_benchmark_rpi.py`, and `23_benchmark_aws.py` contain the server addresses used in the original experiment. Update `API_URL` before running a new experiment. The original AWS public IP address is no longer active because the instance was terminated.

## Local phase results

- `/predict`: 13/13 successful requests
- Mean inference time: 110.46 ms
- Mean end-to-end time: 853.32 ms
- Mean server time: 383.51 ms
- Network and transfer overhead: 469.80 ms
- Effective throughput: 43.54 Mbps
- Correlation between image size and transfer time: 0.999
- Linear regression: R² = 0.997

These exploratory local results and the final three-image edge–cloud benchmark
were produced in separate experimental phases with different input sets and
procedures. Their absolute latency values should not be compared directly.

## Paired `/health` measurements

- 100 LAN and 100 5G measurements
- HTTP 200: 100/100 in both scenarios
- LAN mean: 3.181 ms
- 5G mean: 3.782 ms
- Mean paired difference: 0.601 ms
- 95% confidence interval: [0.370, 0.831] ms
- Paired t-test: p = 1.236e-06
- Wilcoxon signed-rank test: p = 6.587e-12

## Methodological limitation

UERANSIM does not implement a complete physical 5G NR radio layer. The results represent application-level response time through a simulated UE/gNB, the Open5GS user plane, the local Ethernet network, and the internet path to AWS. They do not measure propagation, interference, or the air-interface performance of a commercial 5G network.

## Security

- The private AWS `.pem` key is not included.
- The AWS key pair and security group were deleted after the experiment.
- The EC2 instance was terminated and the EBS volume was deleted.
- `ns-ue.example.yaml` contains placeholders instead of real subscriber credentials.
- Never commit `.env` files, private keys, or real UE authentication data to a public repository.

See [SECURITY.md](SECURITY.md) for details.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Citation and third-party software

Citation metadata is available in [CITATION.cff](CITATION.cff). Third-party components retain their own licenses; see [THIRD_PARTY.md](THIRD_PARTY.md).

## Project status

The local and AWS edge–cloud phases are complete. This repository preserves the source code, sanitized configuration examples, raw measurements, statistical summaries, and charts required to document and reproduce the thesis experiment.
