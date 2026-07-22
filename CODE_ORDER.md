# Python program order

## Phase 1 — Server application

1. `python/01_server/01_main_basic.py` — initial FastAPI inference server.
2. `python/01_server/02_main_fastapi_metrics.py` — final MobileNetV2 server with performance metrics.

## Phase 2 — Client and basic benchmarks

3. `python/02_client_benchmark/03_client.py` — sends one `/predict` request.
4. `python/02_client_benchmark/04_prepare_images.py` — creates 224, 640, and 1280 px test images.
5. `python/02_client_benchmark/05_benchmark_rpi.py` — repeated Raspberry Pi measurements with a warm-up request.
6. `python/02_client_benchmark/06_analyze_results.py` — analyzes one benchmark CSV file.
7. `python/02_client_benchmark/07_compare_results.py` — compares multiple benchmark CSV files.
8. `python/02_client_benchmark/08_plot_results.py` — creates the initial latency and inference charts.

## Phase 3 — Local E2E, LAN, and 5G analysis

9. `python/03_local_analysis/09_create_e2e_summary_csv.py`
10. `python/03_local_analysis/10_create_lan_vs_5g_summary_csv.py`
11. `python/03_local_analysis/11_file_size_vs_transfer_regression.py`
12. `python/03_local_analysis/12_server_vs_network_time_chart.py`
13. `python/03_local_analysis/13_repeated_tests_summary_csv.py`
14. `python/03_local_analysis/14_repeated_tests_statistics.py`

## Phase 4 — Paired `/health` analysis

15. `python/04_health_analysis/15_analyze_health.py`
16. `python/04_health_analysis/16_health_paired_results_csv.py`
17. `python/04_health_analysis/17_health_final_summary_csv.py`
18. `python/04_health_analysis/18_health_paired_differences_chart.py`
19. `python/04_health_analysis/19_health_total_difference_distribution.py`
20. `python/04_health_analysis/20_http_200_check.py`

## Phase 5 — AWS and final edge–cloud comparison

21. `python/05_aws_edge_cloud/21_tensorflow_cpu_check.py`
22. `python/05_aws_edge_cloud/22_load_mobilenetv2.py`
23. `python/05_aws_edge_cloud/23_benchmark_aws.py`
24. `python/05_aws_edge_cloud/24_aws_direct_and_5g_averages_224.py`
25. `python/05_aws_edge_cloud/25_aws_six_test_averages.py`
26. `python/05_aws_edge_cloud/26_rpi_aws_direct_comparison.py`
27. `python/05_aws_edge_cloud/27_rpi_aws_5g_fair_comparison.py`
28. `python/05_aws_edge_cloud/28_create_edge_cloud_summary_csv.py`
29. `python/05_aws_edge_cloud/29_total_latency_chart.py`
30. `python/05_aws_edge_cloud/30_network_latency_chart.py`
31. `python/05_aws_edge_cloud/31_inference_time_chart.py`

Programs 9–14, 16–22, and 24–31 were originally executed as inline Python blocks. They are stored here as standalone `.py` files to improve readability and reproducibility.
