from pathlib import Path

import pandas as pd


base = Path.home() / "mec-results"
lan = pd.read_csv(base / "health-tests" / "lan" / "health.csv")
fiveg = pd.read_csv(base / "health-tests" / "fiveg" / "health.csv")
output_path = base / "health-tests-paired-results.csv"

required = {"run", "connect_s", "total_s", "http_code"}
if not required.issubset(lan.columns) or not required.issubset(fiveg.columns):
    raise ValueError("The CSV files do not contain the expected columns.")
if len(lan) != len(fiveg):
    raise ValueError("LAN and 5G do not contain the same number of measurements.")
if not lan["run"].equals(fiveg["run"]):
    raise ValueError("The paired measurement run numbers do not match.")

paired = pd.DataFrame({
    "run": lan["run"],
    "lan_connect_ms": lan["connect_s"] * 1000,
    "fiveg_connect_ms": fiveg["connect_s"] * 1000,
    "connect_diff_5g_minus_lan_ms": (
        fiveg["connect_s"] - lan["connect_s"]
    ) * 1000,
    "lan_total_ms": lan["total_s"] * 1000,
    "fiveg_total_ms": fiveg["total_s"] * 1000,
    "total_diff_5g_minus_lan_ms": (
        fiveg["total_s"] - lan["total_s"]
    ) * 1000,
    "lan_http_code": lan["http_code"],
    "fiveg_http_code": fiveg["http_code"],
})

paired.to_csv(output_path, index=False, float_format="%.6f")
print(f"Saved: {output_path}")
