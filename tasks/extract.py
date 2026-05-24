import pandas as pd
import random
from datetime import datetime, timedelta
import os

def extract_sales_data(num_records: int = 500) -> str:
    """Extract: Generate and save raw sales data."""
    print("  [EXTRACT] Pulling sales data from source...")
    random.seed(99)

    products  = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]
    regions   = ["North", "South", "East", "West"]
    reps      = [f"REP{str(i).zfill(3)}" for i in range(1, 11)]
    start     = datetime(2024, 1, 1)
    records   = []

    for i in range(num_records):
        qty   = random.randint(1, 30)
        price = round(random.uniform(50, 1500), 2)
        date  = start + timedelta(days=random.randint(0, 364))
        records.append({
            "sale_id":    i + 1,
            "sale_date":  date.strftime("%Y-%m-%d"),
            "product":    random.choice(products),
            "region":     random.choice(regions),
            "sales_rep":  random.choice(reps),
            "quantity":   qty,
            "unit_price": price,
            "revenue":    round(qty * price, 2),
            "status":     random.choice(["complete", "complete", "complete", "pending", "cancelled"])
        })

    os.makedirs("data/raw", exist_ok=True)
    path = "data/raw/sales_raw.csv"
    pd.DataFrame(records).to_csv(path, index=False)
    print(f"  [EXTRACT] Done — {num_records} records saved to {path}")
    return path