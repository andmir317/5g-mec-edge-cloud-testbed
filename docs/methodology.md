# Measurement methodology

## `/predict` benchmark

1. The same FastAPI application and MobileNetV2 model were deployed on the Raspberry Pi 5 and the AWS EC2 instance.
2. The same 224, 640, and 1280 px test images were used in both scenarios.
3. A warm-up request was executed before each benchmark and was not written to the CSV file.
4. Each scenario was repeated 10 times.
5. The following metrics were recorded:
   - preprocessing time;
   - inference time;
   - total server time;
   - total client-observed request time;
   - estimated network and client time;
   - process CPU and RAM usage;
   - system RAM usage;
   - Raspberry Pi temperature.

`estimated_network_client_time_ms` is calculated as total client-observed time minus total server time. It includes HTTP and client-side overhead and must not be interpreted as pure network latency.

The exploratory local end-to-end dataset and the final three-image edge–cloud
dataset were collected in separate experimental phases with different input
sets and benchmark procedures. Their absolute latency values are reported for
their respective phases and should not be compared directly.

## `/health` benchmark

LAN and 5G measurements were paired by run number. For 100 pairs, the analysis calculated descriptive statistics, paired differences, a 95% confidence interval, a paired t-test, and a Wilcoxon signed-rank test.

## Edge–cloud comparison

For the main comparison, both scenarios were initiated from the same `ue-ns` network namespace:

```text
ue-ns → Open5GS/UERANSIM → Raspberry Pi 5
ue-ns → Open5GS/UERANSIM → internet → AWS EC2
```

This kept the client side constant while changing the location of the application server.
