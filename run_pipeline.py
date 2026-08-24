import json

from src.generate_telemetry import generate_telemetry
from src.ingest_telemetry import ingest_telemetry_in_chunks


def run_pipeline():
    print("Step 1: Generating synthetic telemetry data...")

    raw_file = generate_telemetry(record_count=2000)

    print("\nStep 2: Ingesting and validating telemetry data...")

    audit_report = ingest_telemetry_in_chunks(
        input_file=raw_file,
        chunk_size=500
    )

    print("\nPipeline completed successfully.")
    print(json.dumps(audit_report, indent=4))


if __name__ == "__main__":
    run_pipeline()