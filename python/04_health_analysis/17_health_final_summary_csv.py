from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


base = Path.home() / "mec-results"
lan = pd.read_csv(base / "health-tests" / "lan" / "health.csv")
fiveg = pd.read_csv(base / "health-tests" / "fiveg" / "health.csv")
output_path = base / "health-tests-final-summary.csv"

for frame in (lan, fiveg):
    frame["connect_ms"] = frame["connect_s"] * 1000
    frame["total_ms"] = frame["total_s"] * 1000

rows = []

for metric in ("connect", "total"):
    lan_values = lan[f"{metric}_ms"]
    fiveg_values = fiveg[f"{metric}_ms"]
    differences = fiveg_values - lan_values
    n = len(differences)

    mean_diff = differences.mean()
    std_diff = differences.std(ddof=1)
    margin = stats.t.ppf(0.975, n - 1) * std_diff / np.sqrt(n)
    t_result = stats.ttest_rel(fiveg_values, lan_values)
    w_result = stats.wilcoxon(fiveg_values, lan_values)
    shapiro_result = stats.shapiro(differences)

    rows.append({
        "metric": metric,
        "n": n,
        "lan_mean_ms": lan_values.mean(),
        "lan_median_ms": lan_values.median(),
        "fiveg_mean_ms": fiveg_values.mean(),
        "fiveg_median_ms": fiveg_values.median(),
        "mean_diff_ms": mean_diff,
        "median_diff_ms": differences.median(),
        "diff_std_ms": std_diff,
        "ci95_lower_ms": mean_diff - margin,
        "ci95_upper_ms": mean_diff + margin,
        "relative_overhead_percent": (
            mean_diff / lan_values.mean() * 100
        ),
        "cohens_dz": mean_diff / std_diff,
        "paired_t_statistic": t_result.statistic,
        "paired_t_p_value": t_result.pvalue,
        "wilcoxon_statistic": w_result.statistic,
        "wilcoxon_p_value": w_result.pvalue,
        "shapiro_w": shapiro_result.statistic,
        "shapiro_p_value": shapiro_result.pvalue,
    })

pd.DataFrame(rows).to_csv(
    output_path,
    index=False,
    float_format="%.10g",
)

print(f"Saved: {output_path}")
