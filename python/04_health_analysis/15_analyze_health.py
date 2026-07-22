#!/usr/bin/env python3

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

base = Path.home() / "mec-results"
lan_path = base / "health-tests" / "lan" / "health.csv"
fiveg_path = base / "health-tests" / "fiveg" / "health.csv"

lan = pd.read_csv(lan_path)
fiveg = pd.read_csv(fiveg_path)

required = {"run", "connect_s", "total_s", "http_code"}
if not required.issubset(lan.columns) or not required.issubset(fiveg.columns):
    raise ValueError("The CSV files do not contain the expected columns.")

if len(lan) != len(fiveg):
    raise ValueError("LAN and 5G do not contain the same number of measurements.")

if not lan["run"].equals(fiveg["run"]):
    raise ValueError("The paired measurement run numbers do not match.")

if not ((lan["http_code"] == 200).all() and (fiveg["http_code"] == 200).all()):
    raise ValueError("Not all HTTP requests returned status code 200.")

for df in (lan, fiveg):
    df["connect_ms"] = df["connect_s"] * 1000
    df["total_ms"] = df["total_s"] * 1000

results = []

for metric in ["connect_ms", "total_ms"]:
    metric_name = metric.replace("_ms", "")

    for path_name, df in [("LAN", lan), ("5G", fiveg)]:
        values = df[metric]
        results.append({
            "analysis_type": "descriptive",
            "metric": metric_name,
            "path": path_name,
            "n": len(values),
            "mean_ms": values.mean(),
            "median_ms": values.median(),
            "std_ms": values.std(ddof=1),
            "mean_diff_ms": np.nan,
            "median_diff_ms": np.nan,
            "diff_std_ms": np.nan,
            "ci95_lower_ms": np.nan,
            "ci95_upper_ms": np.nan,
            "t_statistic": np.nan,
            "t_p_value": np.nan,
            "wilcoxon_statistic": np.nan,
            "wilcoxon_p_value": np.nan
        })

    diff = fiveg[metric] - lan[metric]
    n = len(diff)
    mean_diff = diff.mean()
    median_diff = diff.median()
    diff_std = diff.std(ddof=1)
    margin = stats.t.ppf(0.975, n - 1) * diff_std / np.sqrt(n)
    t_result = stats.ttest_rel(fiveg[metric], lan[metric])

    try:
        w_result = stats.wilcoxon(fiveg[metric], lan[metric])
        w_stat = w_result.statistic
        w_p = w_result.pvalue
    except ValueError:
        w_stat = np.nan
        w_p = np.nan

    results.append({
        "analysis_type": "paired_difference",
        "metric": metric_name,
        "path": "5G-LAN",
        "n": n,
        "mean_ms": np.nan,
        "median_ms": np.nan,
        "std_ms": np.nan,
        "mean_diff_ms": mean_diff,
        "median_diff_ms": median_diff,
        "diff_std_ms": diff_std,
        "ci95_lower_ms": mean_diff - margin,
        "ci95_upper_ms": mean_diff + margin,
        "t_statistic": t_result.statistic,
        "t_p_value": t_result.pvalue,
        "wilcoxon_statistic": w_stat,
        "wilcoxon_p_value": w_p
    })

summary = pd.DataFrame(results)
summary_path = base / "health-tests-summary.csv"
summary.to_csv(summary_path, index=False, float_format="%.10g")

connect_diff = fiveg["connect_ms"] - lan["connect_ms"]
total_diff = fiveg["total_ms"] - lan["total_ms"]

connect_stats = summary[
    (summary["analysis_type"] == "paired_difference") &
    (summary["metric"] == "connect")
].iloc[0]

total_stats = summary[
    (summary["analysis_type"] == "paired_difference") &
    (summary["metric"] == "total")
].iloc[0]

significant = total_stats["t_p_value"] < 0.05
conclusion = (
    "The paired t-test indicates a statistically significant difference."
    if significant else
    "The paired t-test does not indicate a statistically significant difference."
)

report = f"""ANALYSIS OF 100 PAIRED /health MEASUREMENTS

Number of paired measurements: {len(lan)}
Successful LAN requests: {(lan['http_code'] == 200).sum()}/{len(lan)}
Successful 5G requests: {(fiveg['http_code'] == 200).sum()}/{len(fiveg)}

CONNECTION TIME
LAN mean: {lan['connect_ms'].mean():.3f} ms
LAN median: {lan['connect_ms'].median():.3f} ms
5G mean: {fiveg['connect_ms'].mean():.3f} ms
5G median: {fiveg['connect_ms'].median():.3f} ms
Mean paired difference 5G - LAN: {connect_stats['mean_diff_ms']:.3f} ms
Median difference: {connect_stats['median_diff_ms']:.3f} ms
Standard deviation of the differences: {connect_stats['diff_std_ms']:.3f} ms
95% confidence interval: [{connect_stats['ci95_lower_ms']:.3f}, {connect_stats['ci95_upper_ms']:.3f}] ms
Paired t-test: t = {connect_stats['t_statistic']:.4f}, p = {connect_stats['t_p_value']:.6f}
Wilcoxon test: W = {connect_stats['wilcoxon_statistic']:.4f}, p = {connect_stats['wilcoxon_p_value']:.6f}

TOTAL TIME
LAN mean: {lan['total_ms'].mean():.3f} ms
LAN median: {lan['total_ms'].median():.3f} ms
5G mean: {fiveg['total_ms'].mean():.3f} ms
5G median: {fiveg['total_ms'].median():.3f} ms
Mean paired difference 5G - LAN: {total_stats['mean_diff_ms']:.3f} ms
Median difference: {total_stats['median_diff_ms']:.3f} ms
Standard deviation of the differences: {total_stats['diff_std_ms']:.3f} ms
95% confidence interval: [{total_stats['ci95_lower_ms']:.3f}, {total_stats['ci95_upper_ms']:.3f}] ms
Paired t-test: t = {total_stats['t_statistic']:.4f}, p = {total_stats['t_p_value']:.6f}
Wilcoxon test: W = {total_stats['wilcoxon_statistic']:.4f}, p = {total_stats['wilcoxon_p_value']:.6f}

CONCLUSION
{conclusion}
The conclusion is based on total request time and a significance level of 0.05.
A positive difference means that the 5G path is slower; a negative difference means it is faster.
"""

report_path = base / "health-tests-statistics.txt"
report_path.write_text(report, encoding="utf-8")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].boxplot(
    [lan["connect_ms"], fiveg["connect_ms"]],
    labels=["LAN", "5G"]
)
axes[0].set_title("Connection establishment time")
axes[0].set_ylabel("Time (ms)")
axes[0].grid(axis="y", alpha=0.3)

axes[1].boxplot(
    [lan["total_ms"], fiveg["total_ms"]],
    labels=["LAN", "5G"]
)
axes[1].set_title("Total /health request time")
axes[1].set_ylabel("Time (ms)")
axes[1].grid(axis="y", alpha=0.3)

fig.suptitle("LAN and 5G MEC path comparison — 100 paired measurements")
fig.tight_layout()

graph_path = base / "health-latency-comparison.png"
fig.savefig(graph_path, dpi=300, bbox_inches="tight")
plt.close(fig)

print(f"Script path: {Path(__file__)}")
