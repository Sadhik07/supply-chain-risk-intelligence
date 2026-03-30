import os
import numpy as np
import pandas as pd

np.random.seed(42)
N = 2500

suppliers = [f"SUP_{i:03d}" for i in range(1, 41)]
products = [f"PRD_{i:03d}" for i in range(1, 81)]
regions = ["North", "South", "East", "West"]
months = list(range(1, 13))

supplier_risk = {s: np.random.choice([0, 1, 2], p=[0.5, 0.35, 0.15]) for s in suppliers}

rows = []
for _ in range(N):
    supplier = np.random.choice(suppliers)
    product = np.random.choice(products)
    region = np.random.choice(regions)
    month = np.random.choice(months)

    demand_base = np.random.randint(80, 500)
    seasonal_boost = 40 if month in [10, 11, 12] else 0
    historical_demand = demand_base + seasonal_boost + np.random.randint(-25, 26)

    order_quantity = max(20, int(historical_demand * np.random.uniform(0.6, 1.2)))
    inventory_on_hand = np.random.randint(10, 350)
    reorder_point = np.random.randint(40, 180)
    promised_lead_time_days = np.random.randint(3, 15)
    unit_cost = round(np.random.uniform(10, 250), 2)
    defect_rate = round(np.random.uniform(0.0, 0.12), 3)

    supplier_delay_factor = supplier_risk[supplier]
    region_penalty = 1 if region in ["West", "South"] else 0
    actual_lead_time_days = promised_lead_time_days + np.random.randint(-1, 4) + supplier_delay_factor + region_penalty
    actual_lead_time_days = max(1, actual_lead_time_days)

    stockout_flag = int(historical_demand > (inventory_on_hand + order_quantity * 0.35))
    late_delivery_flag = int(actual_lead_time_days - promised_lead_time_days > 3)

    rows.append(
        {
            "supplier_id": supplier,
            "product_id": product,
            "region": region,
            "month": month,
            "historical_demand": historical_demand,
            "order_quantity": order_quantity,
            "inventory_on_hand": inventory_on_hand,
            "reorder_point": reorder_point,
            "promised_lead_time_days": promised_lead_time_days,
            "actual_lead_time_days": actual_lead_time_days,
            "unit_cost": unit_cost,
            "defect_rate": defect_rate,
            "stockout_flag": stockout_flag,
            "late_delivery_flag": late_delivery_flag,
        }
    )

os.makedirs("data/raw", exist_ok=True)
df = pd.DataFrame(rows)
df.to_csv("data/raw/supply_chain_data.csv", index=False)
print("Created data/raw/supply_chain_data.csv with shape:", df.shape)
