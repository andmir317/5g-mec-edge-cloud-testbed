# Reproducibility

## Recorded software environment

- Ubuntu 24.04
- UERANSIM v3.3.0
- TensorFlow 2.21.0

## Local system startup order

1. Start MongoDB.
2. Start the Open5GS network functions.
3. Enable IPv4 forwarding and configure NAT.
4. Create the host-to-namespace veth link.
5. Start the UERANSIM gNB.
6. Start the UERANSIM UE inside `ue-ns`.
7. Verify registration and PDU session establishment.
8. Verify `uesimtun0` and the default route.
9. Start the FastAPI application on the Raspberry Pi or cloud server.
10. Verify the `/health` endpoint.
11. Warm up the MobileNetV2 model.
12. Run the benchmark and analysis programs.

## Configuration safety

`config/ueransim/ns-ue.example.yaml` does not contain the real subscriber key, OP/OPC value, IMEI, or home-network public key. Before use, create a local copy and enter values matching the Open5GS subscriber:

```bash
cp config/ueransim/ns-ue.example.yaml config/ueransim/ns-ue.local.yaml
```

Files matching `*.local.yaml` are excluded by `.gitignore`.
