# Feast Feature Store

A production-style **Feast** feature store setup demonstrating offline/online feature management, schema definitions, point-in-time retrieval, and feature materialization for ML serving pipelines.

## Overview

This repository provides a self-contained Feast feature repository designed to decouple feature engineering from model serving:

- **Feature Definitions (eature_repo/feature_definitions.py)** – Entity and FeatureView schemas defining typed features and TTLs.
- **Store Configuration (eature_repo/feature_store.yaml)** – Configures the local registry, offline store, and online store backend.
- **Data & Materialization (eature_repo/sample_data.py, eature_repo/materialize.py)** – Generates sample feature datasets and materializes the latest feature values from the offline store into the online store.
- **Feature Retrieval & Validation (eature_repo/fetch_features.py, eature_repo/test_workflow.py)** – Queries online features for low-latency inference and validates the end-to-end workflow.

## Quickstart

1. **Install dependencies:**
   `ash
   python -m venv .venv
   source .venv/bin/activate   # On Windows: .venv\Scripts\activate
   pip install feast pandas
Apply feature definitions to the registry:
cd feature_repo
feast apply
Materialize features & fetch online values:
python sample_data.py
python materialize.py
python fetch_features.py
Run the end-to-end workflow check:
python test_workflow.py
