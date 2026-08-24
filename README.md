# \# AgriOps Intelligence Copilot

# 

# An end-to-end Data Science and GenAI portfolio project for analyzing \*\*synthetic agricultural equipment telemetry\*\*. The project demonstrates enterprise-style batch ingestion, data-quality validation, fuel anomaly detection, maintenance-risk analysis, and explainable operational insights.

# 

# \## Disclaimer

# 

# This is an independent learning and portfolio project.

# 

# \- All data in this repository is synthetic.

# \- No confidential employer, customer, client, machine, field, or production data is used.

# \- The project is not affiliated with, endorsed by, or created for any employer or client.

# \- Agricultural equipment is used only as a generic domain scenario.

# 

# \## Business Problem

# 

# Equipment telemetry can contain early signals of inefficient fuel consumption, unusual operating conditions, and maintenance risk. Operations teams need a reliable way to ingest large telemetry files, validate data quality, identify unusual fuel-efficiency patterns, and create review-ready insights.

# 

# \## Project Goals

# 

# \- Generate safe synthetic telemetry data.

# \- Process telemetry CSV files using chunked Pandas ingestion.

# \- Validate schema, missing values, invalid ranges, and duplicate event IDs.

# \- Store invalid records in a rejected-data area.

# \- Produce an audit report for every pipeline run.

# \- Engineer features such as fuel per acre and high-temperature flags.

# \- Train an Isolation Forest model for fuel anomaly detection.

# \- Build a future Streamlit dashboard and GenAI explanation layer.

# 

# \## Architecture

# 

# ```text

# Synthetic telemetry CSV

# &#x20;       |

# &#x20;       v

# Chunked ingestion and quality validation

# &#x20;       |

# &#x20;       +--> Rejected records and duplicates

# &#x20;       |

# &#x20;       v

# Curated telemetry dataset

# &#x20;       |

# &#x20;       v

# Feature engineering and anomaly detection

# &#x20;       |

# &#x20;       v

# Review queue and dashboard

# ```

# 

# \## Repository Structure

# 

# ```text

# agriops-intelligence-copilot/

# |

# |-- data/

# |   |-- raw/          # Incoming synthetic telemetry files

# |   |-- processed/    # Curated ML-ready datasets

# |   |-- rejected/     # Invalid and duplicate records

# |   `-- audit/        # Pipeline audit reports

# |

# |-- models/           # Saved ML models (ignored by Git)

# |-- notebooks/        # Exploratory notebooks

# |-- src/

# |   |-- generate\_telemetry.py

# |   |-- ingest\_telemetry.py

# |   |-- train\_fuel\_anomaly\_model.py

# |   `-- genai\_summary.py

# |

# |-- tests/

# |-- app.py

# |-- run\_pipeline.py

# `-- requirements.txt

# ```

# 

# \## Tech Stack

# 

# \- Python

# \- Pandas and NumPy

# \- Scikit-learn

# \- Streamlit

# \- Plotly

# \- Pytest

# \- Git and GitHub

# 

# \## Setup

# 

# Clone the repository:

# 

# ```bat

# git clone git@github.com:krnavinraj94/agriops-intelligence-copilot.git

# cd agriops-intelligence-copilot

# ```

# 

# Create and activate a virtual environment on Windows:

# 

# ```bat

# python -m venv .venv

# .venv\\Scripts\\activate.bat

# ```

# 

# Install dependencies:

# 

# ```bat

# pip install -r requirements.txt

# ```

# 

# \## Run the Pipeline

# 

# Generate synthetic telemetry and run validation:

# 

# ```bat

# python run\_pipeline.py

# ```

# 

# The pipeline creates:

# 

# ```text

# data/raw/telemetry\_<timestamp>.csv

# data/processed/telemetry\_<timestamp>\_curated.csv

# data/rejected/telemetry\_<timestamp>\_rejected.csv

# data/rejected/telemetry\_<timestamp>\_duplicates.csv

# data/audit/telemetry\_<timestamp>\_audit.json

# ```

# 

# \## Data Quality Controls

# 

# The ingestion pipeline validates:

# 

# \- Required columns and schema.

# \- Null values in business-critical fields.

# \- Allowed operation types.

# \- Numeric ranges for engine load, temperature, speed, fuel, and soil moisture.

# \- Zero or negative acreage and fuel values.

# \- Duplicate `event\_id` values within and across chunks.

# \- Batch-level audit reconciliation.

# 

# Example reconciliation:

# 

# ```text

# Input records     : 2,005

# Curated records   : 1,980

# Rejected records  : 20

# Duplicate records : 5

# ```

# 

# \## Machine Learning Roadmap

# 

# The next phase trains an Isolation Forest model using the curated telemetry dataset.

# 

# Planned features include:

# 

# \- Fuel per acre.

# \- Machine and operation-level fuel baseline.

# \- Fuel-efficiency gap.

# \- Engine load percentage.

# \- Engine temperature.

# \- Acres covered.

# \- Soil moisture.

# \- Time-based operating features.

# 

# For future supervised learning, reviewed operational cases can be labeled as confirmed anomalies or normal events. The project can then compare Isolation Forest with an XGBoost classifier using PR AUC, precision, recall, F1/F-beta, and alert volume.

# 

# \## Current Status

# 

# \- \[x] Repository structure created.

# \- \[x] Python virtual environment configured.

# \- \[x] Synthetic telemetry generator implemented.

# \- \[x] Chunked Pandas ingestion implemented.

# \- \[x] Schema and data-quality validation implemented.

# \- \[x] Rejected-record and duplicate quarantine implemented.

# \- \[x] Audit report generation implemented.

# \- \[ ] Isolation Forest anomaly model.

# \- \[ ] Streamlit dashboard.

# \- \[ ] GenAI operational-summary layer.

# \- \[ ] Unit tests and CI pipeline.

# 

# \## Author

# 

# Navin Raj  

# Data Science and GenAI Learner | Mainframe-to-Data Science Transition

