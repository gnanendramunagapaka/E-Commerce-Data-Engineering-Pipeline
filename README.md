# E-Commerce Data Engineering Pipeline

An end-to-end data engineering project built using Python, Pandas, PostgreSQL and AWS services to extract, transform, validate, store and analyse real-world e-commerce data.

## Project Overview

This project uses the **Olist Brazilian E-Commerce Public Dataset** to build a data pipeline that processes approximately 451,464 records across six datasets.

The pipeline demonstrates local ETL processing, relational database integration, automated data validation, cloud storage and serverless analytics using Amazon Athena.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Database | PostgreSQL |
| SQL Analytics | PostgreSQL SQL, Amazon Athena |
| Cloud Storage | Amazon S3 |
| Data Catalog | AWS Glue |
| AWS Integration | Boto3 |
| Testing | Pytest |
| Version Control | Git, GitHub |

## Architecture

The project contains two connected data workflows:

**Local ETL Pipeline**

Raw CSV datasets → Python Extraction → Pandas Transformation → Data Validation → PostgreSQL → SQL Analytics

**AWS Analytics Pipeline**

Raw CSV datasets → Python Boto3 → Amazon S3 → AWS Glue Crawler → Glue Data Catalog → Amazon Athena → Analytical Queries

See [Architecture Diagram](docs/architecture.md).

## Dataset

Source: [Olist Brazilian E-Commerce Public Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Six datasets were used:

| Dataset | Records |
|---|---:|
| Orders | 99,441 |
| Customers | 99,441 |
| Order Items | 112,650 |
| Payments | 103,886 |
| Products | 32,951 |
| Sellers | 3,095 |
| **Total** | **451,464** |

## ETL Pipeline

1. **Extraction:** Read the raw CSV datasets using Python and Pandas.
2. **Transformation:** Clean and prepare datasets for database loading.
3. **Validation:** Check data quality, missing values, duplicates and relationships.
4. **Loading:** Load processed datasets into PostgreSQL.
5. **Verification:** Check loaded records and pipeline execution results.

The pipeline can be executed using:

```bash
python main.py
```

## AWS Integration

- Uploaded all six raw datasets to a private Amazon S3 bucket.
- Integrated Python with Amazon S3 using Boto3.
- Configured AWS Glue database and crawler.
- Discovered the six datasets in the Glue Data Catalog.
- Queried the datasets using Amazon Athena.
- Verified all six dataset row counts against the expected totals.

## Analytical Queries

Six analytical queries were developed in Amazon Athena:

1. Monthly Revenue Analysis
2. Top 10 Products by Revenue
3. Top 10 Sellers by Revenue
4. Payment Method Analysis
5. Order Status Distribution
6. Delivery Performance Analysis

The queries demonstrate joins, CTEs, aggregations, window functions, date functions and conditional calculations.

See `sql/athena_analytics.sql` for the analytical SQL queries.

## Key Business Insights

- November 2017 recorded approximately R$1.19 million in revenue.
- The highest-revenue product generated R$63,885.
- The highest-revenue seller generated R$229,472.63.
- Credit cards contributed 78.34% of total payment value.
- Delivered orders represented 97.02% of all orders.
- The analysed delivered orders achieved a 91.89% on-time delivery rate.

## Testing

Automated testing was performed using Pytest.

**Result: 17 tests passed.**

Tests cover extraction, transformation and data validation modules.

Run tests using:

```bash
python -m pytest -v
```

## Project Structure

```text
E-Commerce-Data-Engineering-Pipeline/
│
├── data/
│   └── raw/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validation.py
│   ├── load.py
│   ├── pipeline.py
│   ├── s3_client.py
│   ├── s3_upload.py
│   └── s3_verify.py
│
├── sql/
│   └── athena_analytics.sql
│
├── tests/
├── docs/
│   └── architecture.md
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Execution

### 1. Clone the repository

```bash
git clone https://github.com/gnanendramunagapaka/E-Commerce-Data-Engineering-Pipeline.git
cd E-Commerce-Data-Engineering-Pipeline
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure services

- Configure PostgreSQL and the project database.
- Place the six source CSV files in the expected `data/raw/` directory.
- For AWS integration, configure credentials securely through environment variables in a local `.env` file.
- Never commit `.env` or AWS credentials to GitHub.

### 5. Run the ETL pipeline

```bash
python main.py
```

### 6. Run automated tests

```bash
python -m pytest -v
```

## Future Enhancements

- Implement scalable transformations using PySpark.
- Add AWS Glue ETL jobs for managed cloud processing.
- Introduce incremental data loading.
- Add data orchestration and scheduling.
- Build dashboards for business performance monitoring.

## Author

**MUNAGAPAKA SAI GNANENDRA**

GitHub: [gnanendramunagapaka](https://github.com/gnanendramunagapaka)

---

*Developed as an end-to-end Data Engineering project to demonstrate practical ETL, SQL, database and AWS cloud data analytics skills.*
