import pandas as pd
import json
import os
from datetime import datetime

def load_to_warehouse(input_path: str) -> dict:
    """Load: Simulate loading to a data warehouse."""
    print("  [LOAD] Writing to warehouse (simulated)...")

    df = pd.read_csv(input_path)

    # Simulate warehouse write — save as partitioned files by region
    os.makedirs("data/warehouse", exist_ok=True)
    for region, group in df.groupby("region"):
        region_path = f"data/warehouse/{region.lower()}_sales.csv"
        group.to_csv(region_path, index=False)

    # Write load manifest
    manifest = {
        "load_timestamp": datetime.now().isoformat(),
        "source_file":    input_path,
        "rows_loaded":    len(df),
        "regions":        list(df["region"].unique()),
        "status":         "success"
    }
    with open("data/warehouse/manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)

    print(f"  [LOAD] Done — {len(df)} rows loaded across {len(df['region'].unique())} regions")
    return manifest