import csv
import math
from pathlib import Path
from statistics import mean, median, stdev

from scipy import stats


base = Path.home() / "mec-results"
input_path = base / "repeated-tests-summary.csv"
output_path = base / "repeated-tests-statistics.txt"

with input_path.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

lan = [float(row["lan_transfer_ms"]) for row in rows]
fiveg = [float(row["fiveg_transfer_ms"]) for row in rows]
differences = [fiveg_value - lan_value for lan_value, fiveg_value in zip(lan, fiveg)]

n = len(differences)
mean_diff = mean(differences)
median_diff = median(differences)
std_diff = stdev(differences)
margin = stats.t.ppf(0.975, n - 1) * std_diff / math.sqrt(n)
t_result = stats.ttest_rel(fiveg, lan)

significant = t_result.pvalue < 0.05

if significant:
    conclusion = (
        "At the 0.05 significance level, a statistically significant\n"
        "difference was found between the direct LAN path and the UERANSIM/Open5GS path."
    )
else:
    conclusion = (
        "At the 0.05 significance level, no statistically significant\n"
        "difference was found between the direct LAN path and the UERANSIM/Open5GS path.\n"
        "The additional network overhead was small compared with variations in transfer time,\n"
        "system load, and processing time on the MEC server."
    )

report = f"""LAN AND 5G/OPEN5GS PATH COMPARISON

Number of paired measurements: {n}
Mean difference 5G - LAN: {mean_diff:.2f} ms
Median difference: {median_diff:.2f} ms
Standard deviation: {std_diff:.2f} ms
95% confidence interval: [{mean_diff - margin:.2f}, {mean_diff + margin:.2f}] ms
t-statistic: {t_result.statistic:.3f}
p-value: {t_result.pvalue:.3f}

Conclusion:
{conclusion}
"""

output_path.write_text(report, encoding="utf-8")
print(report)
print(f"Saved: {output_path}")
