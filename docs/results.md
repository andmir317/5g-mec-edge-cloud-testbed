# Results summary

## Edge versus cloud through `ue-ns`

| Input | Size | RPi total | AWS total | RPi network/client | AWS network/client | RPi inference | AWS inference |
|---|---:|---:|---:|---:|---:|---:|---:|
| image_224.jpg | 8,435 B | 125.21 ms | 159.61 ms | 12.44 ms | 58.48 ms | 111.01 ms | 99.51 ms |
| image_640.jpg | 39,082 B | 134.05 ms | 167.55 ms | 18.24 ms | 64.09 ms | 109.60 ms | 97.25 ms |
| image_1280.jpg | 105,458 B | 154.99 ms | 215.23 ms | 28.32 ms | 97.76 ms | 108.36 ms | 98.50 ms |

The remote cloud instance provided slightly faster computation, but the additional internet path increased end-to-end response time. The edge advantage increased with input size.

## Local end-to-end analysis

- Mean inference time: 110.46 ms
- Mean server time: 383.51 ms
- Mean end-to-end time: 853.32 ms
- Network and transfer component: 469.80 ms
- Effective throughput: 43.54 Mbps
- Correlation between file size and transfer time: 0.999
- Linear regression R²: 0.997

## `/health` analysis

- LAN mean: 3.181 ms
- 5G mean: 3.782 ms
- Mean paired difference: 0.601 ms
- 95% confidence interval: [0.370, 0.831] ms
- Paired t-test: p = 1.236e-06
- Wilcoxon signed-rank test: p = 6.587e-12
