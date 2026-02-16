# Finnish Road Conditions ELT project


---

## Overview

This project is an end-to-end data engineering pipeline that collects Finnish road condition and weather forecast data from public APIs, processes it into structured analytics datasets, and delivers curated data products for reporting use cases.
This project utilizes Daatabricks free tier environment
The solution demonstrates modern data engineering practices including:

* Extract, Load, Transform
* Automated ingestion pipelines
* Medallion architecture (Bronze → Silver → Gold)
* Databricks Delta Lake
* Workflow automation
* Data modeling and analytics-ready transformations

The goal of the project is to simulate a data platform where raw data is transformed into meaningful insights.

---

## Architecture

### Data Source

Data is ingested from the Fintraffic Digitraffic API where we get data about:

* Road sections
* Weather forecasts
* Road conditions

The pipeline processes time-series data and produces curated analytics datasets.

### Medallion Architecture

The project follows a the following design:

```
Bronze  →  Raw ingestion layer
Silver  →  Cleaned & validated datasets
Gold    →  Aggregated analytics tables
```

#### Bronze Layer

Purpose:

* Store raw API data
* Preserve original schema
* Enable replay and debugging

Tables:

* `bronze.road_sections_raw`
* `bronze.weather_forecasts_raw`

Key characteristics:

* Minimal transformation
* Delta format storage

---

#### Silver Layer

Purpose:

* Clean and standardize datasets
* Handle null values and duplicates
* Apply domain logic and business rules

Transformations include:

* Timestamp normalization
* Road classification logic
* Domain value handling
* Feature engineering

Outputs:

* `silver.road_sections`
* `silver.road_forecasts`

---

#### Gold Layer

Purpose:

* Analytics-ready data products
* Aggregated datasets for reporting and ML

Examples:

* Daily road condition metrics
* Reliability statistics
* Weather impact summaries
* Slippery road indicators

Gold datasets are designed for:

* Power BI reporting
* Feature engineering
* Machine learning experiments

---

## Automation & Orchestration

The pipeline is fully automated using **Databricks Workflows**.

### Job Structure

```
ETL Pipeline Job
 ├── ingest_road_data
 ├── silver_layer
 └── gold_layer
```

Execution order is controlled through task dependencies.

### Workflow Features

* Serverless compute (Free Tier compatible)
* Sequential task execution
* Failure visibility through job runs UI
* Notebook-based orchestration

Pipeline execution can be triggered via:

```
Run Now
Scheduled runs
Future event-based triggers
```

Monitoring:

```
Workflows → Jobs → Runs
```

---

## Technologies Used

### Data Engineering

* Python
* PySpark
* Delta Lake

### Data Modeling

* Star schema concepts
* Domain tables
* Fact table transformations

### Automation

* Databricks Jobs
* Notebook task orchestration


---




## Future Improvements

Planned enhancements include:

* Machine learning models predicting road risk
* Data quality checks and assertions
* Alerting for high-risk road conditions
* ML feature store integration

---

## Learning Outcomes

This project demonstrates:

* Building ELT pipelines
* Automating workflows in Databricks
* Structuring analytics-ready datasets
* Applying real-world data engineering practices

---

## Author

**Mixu Koski-Homi**


---
