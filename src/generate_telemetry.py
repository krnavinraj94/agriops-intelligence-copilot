from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd


def generate_telemetry(record_count=2000):
    np.random.seed(42)

    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)

    run_date = datetime.now().strftime("%Y%m%d_%H%M%S")

    machines = [f"TRACTOR_{i:03d}" for i in range(1, 31)]
    fields = [f"FIELD_{i:03d}" for i in range(1, 61)]

    df = pd.DataFrame({
        "event_id": range(1, record_count + 1),
        "event_timestamp": pd.date_range(
            end=datetime.now(),
            periods=record_count,
            freq="5min"
        ),
        "machine_id": np.random.choice(machines, record_count),
        "field_id": np.random.choice(fields, record_count),
        "operation_type": np.random.choice(
            ["Planting", "Tillage", "Spraying", "Harvesting"],
            record_count
        ),
        "engine_hours": np.round(
            np.random.uniform(100, 5000, record_count),
            2
        ),
        "engine_load_pct": np.round(
            np.random.normal(65, 15, record_count),
            2
        ),
        "engine_temperature_c": np.round(
            np.random.normal(88, 7, record_count),
            2
        ),
        "speed_kmph": np.round(
            np.random.normal(12, 3, record_count),
            2
        ),
        "acres_covered": np.round(
            np.random.uniform(1, 25, record_count),
            2
        ),
        "fuel_used_liters": np.round(
            np.random.normal(35, 8, record_count),
            2
        ),
        "soil_moisture_pct": np.round(
            np.random.uniform(10, 45, record_count),
            2
        )
    })

    df["engine_load_pct"] = df["engine_load_pct"].clip(0, 100)
    df["engine_temperature_c"] = df[
        "engine_temperature_c"
    ].clip(40, 125)
    df["speed_kmph"] = df["speed_kmph"].clip(0, 40)
    df["fuel_used_liters"] = df[
        "fuel_used_liters"
    ].clip(1, 120)

    bad_rows = df.sample(20, random_state=7).index

    df.loc[bad_rows[:5], "machine_id"] = None
    df.loc[bad_rows[5:10], "engine_temperature_c"] = 160
    df.loc[bad_rows[10:15], "fuel_used_liters"] = -5
    df.loc[bad_rows[15:20], "acres_covered"] = 0

    duplicate_rows = df.sample(5, random_state=99)
    df = pd.concat([df, duplicate_rows], ignore_index=True)

    output_file = raw_dir / f"telemetry_{run_date}.csv"
    df.to_csv(output_file, index=False)

    print(f"Raw telemetry file created: {output_file}")
    print(f"Total records written: {len(df)}")
    print(f"Expected invalid records: 20")
    print(f"Expected duplicate records: 5")

    return output_file


if __name__ == "__main__":
    generate_telemetry()