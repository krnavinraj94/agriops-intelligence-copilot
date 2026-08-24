import json
from datetime import datetime
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = [
    "event_id",
    "event_timestamp",
    "machine_id",
    "field_id",
    "operation_type",
    "engine_hours",
    "engine_load_pct",
    "engine_temperature_c",
    "speed_kmph",
    "acres_covered",
    "fuel_used_liters",
    "soil_moisture_pct"
]

VALID_OPERATIONS = {
    "Planting",
    "Tillage",
    "Spraying",
    "Harvesting"
}


def validate_schema(df):
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )


def convert_data_types(df):
    df = df.copy()

    numeric_columns = [
        "event_id",
        "engine_hours",
        "engine_load_pct",
        "engine_temperature_c",
        "speed_kmph",
        "acres_covered",
        "fuel_used_liters",
        "soil_moisture_pct"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"],
        errors="coerce"
    )

    return df


def build_invalid_mask(df):
    invalid_mask = pd.Series(False, index=df.index)

    required_non_null = [
        "event_id",
        "event_timestamp",
        "machine_id",
        "field_id",
        "operation_type"
    ]

    for column in required_non_null:
        invalid_mask |= df[column].isna()

    invalid_mask |= ~df["operation_type"].isin(VALID_OPERATIONS)
    invalid_mask |= df["engine_hours"].lt(0)
    invalid_mask |= df["engine_load_pct"].lt(0)
    invalid_mask |= df["engine_load_pct"].gt(100)
    invalid_mask |= df["engine_temperature_c"].lt(40)
    invalid_mask |= df["engine_temperature_c"].gt(130)
    invalid_mask |= df["speed_kmph"].lt(0)
    invalid_mask |= df["speed_kmph"].gt(50)
    invalid_mask |= df["acres_covered"].le(0)
    invalid_mask |= df["fuel_used_liters"].le(0)
    invalid_mask |= df["soil_moisture_pct"].lt(0)
    invalid_mask |= df["soil_moisture_pct"].gt(100)

    return invalid_mask


def add_features(df):
    df = df.copy()

    df["fuel_per_acre"] = (
        df["fuel_used_liters"] / df["acres_covered"]
    ).round(4)

    df["event_date"] = df["event_timestamp"].dt.date
    df["event_hour"] = df["event_timestamp"].dt.hour

    df["high_engine_temperature_flag"] = (
        df["engine_temperature_c"] > 100
    ).astype(int)

    df["high_engine_load_flag"] = (
        df["engine_load_pct"] > 90
    ).astype(int)

    return df


def append_csv(df, output_file, include_header):
    df.to_csv(
        output_file,
        mode="a",
        index=False,
        header=include_header
    )


def ingest_telemetry_in_chunks(input_file, chunk_size=500):
    input_file = Path(input_file)

    processed_dir = Path("data/processed")
    rejected_dir = Path("data/rejected")
    audit_dir = Path("data/audit")

    for directory in [processed_dir, rejected_dir, audit_dir]:
        directory.mkdir(parents=True, exist_ok=True)

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    file_stem = input_file.stem

    curated_file = processed_dir / f"{file_stem}_curated.csv"
    rejected_file = rejected_dir / f"{file_stem}_rejected.csv"
    duplicates_file = rejected_dir / f"{file_stem}_duplicates.csv"
    audit_file = audit_dir / f"{file_stem}_audit.json"

    for output_file in [
        curated_file,
        rejected_file,
        duplicates_file
    ]:
        if output_file.exists():
            output_file.unlink()

    total_input_records = 0
    total_curated_records = 0
    total_rejected_records = 0
    total_duplicate_records = 0

    curated_header_written = False
    rejected_header_written = False
    duplicates_header_written = False

    processed_event_ids = set()

    reader = pd.read_csv(
        input_file,
        chunksize=chunk_size,
        dtype={
            "machine_id": "string",
            "field_id": "string",
            "operation_type": "string"
        }
    )

    for chunk_number, chunk_df in enumerate(reader, start=1):
        print(
            f"Processing chunk {chunk_number}: "
            f"{len(chunk_df)} rows"
        )

        validate_schema(chunk_df)

        total_input_records += len(chunk_df)

        chunk_df = convert_data_types(chunk_df)

        duplicate_mask = chunk_df["event_id"].duplicated(
            keep="first"
        )

        duplicate_mask |= chunk_df["event_id"].isin(
            processed_event_ids
        )

        duplicates_df = chunk_df[duplicate_mask].copy()
        unique_df = chunk_df[~duplicate_mask].copy()

        processed_event_ids.update(
            unique_df["event_id"]
            .dropna()
            .astype(int)
            .tolist()
        )

        invalid_mask = build_invalid_mask(unique_df)

        rejected_df = unique_df[invalid_mask].copy()
        curated_df = unique_df[~invalid_mask].copy()

        curated_df = add_features(curated_df)

        if not curated_df.empty:
            append_csv(
                curated_df,
                curated_file,
                include_header=not curated_header_written
            )
            curated_header_written = True

        if not rejected_df.empty:
            append_csv(
                rejected_df,
                rejected_file,
                include_header=not rejected_header_written
            )
            rejected_header_written = True

        if not duplicates_df.empty:
            append_csv(
                duplicates_df,
                duplicates_file,
                include_header=not duplicates_header_written
            )
            duplicates_header_written = True

        total_curated_records += len(curated_df)
        total_rejected_records += len(rejected_df)
        total_duplicate_records += len(duplicates_df)

    rejection_rate = 0

    if total_input_records > 0:
        rejection_rate = round(
            (total_rejected_records / total_input_records) * 100,
            2
        )

    audit_report = {
        "run_id": datetime.now().strftime("%Y%m%d_%H%M%S"),
        "source_file": str(input_file),
        "chunk_size": chunk_size,
        "input_records": total_input_records,
        "curated_records": total_curated_records,
        "rejected_records": total_rejected_records,
        "duplicate_records": total_duplicate_records,
        "rejection_rate_pct": rejection_rate,
        "curated_file": str(curated_file),
        "rejected_file": str(rejected_file),
        "duplicates_file": str(duplicates_file)
    }

    with open(audit_file, "w", encoding="utf-8") as file:
        json.dump(audit_report, file, indent=4)

    return audit_report


if __name__ == "__main__":
    raw_files = sorted(Path("data/raw").glob("telemetry_*.csv"))

    if not raw_files:
        raise FileNotFoundError(
            "No raw telemetry CSV found in data/raw."
        )

    latest_file = raw_files[-1]

    result = ingest_telemetry_in_chunks(
        input_file=latest_file,
        chunk_size=500
    )

    print("\nIngestion completed.")
    print(json.dumps(result, indent=4))