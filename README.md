\# Last-Mile Delivery Analytics Pipeline



An end-to-end data engineering and analytics project that transforms raw last-mile delivery data into structured datasets, analytical insights, and interactive business dashboards.



\## Project Overview



This project analyzes last-mile delivery operations to understand delivery success, failure patterns, city-level performance, delivery partner efficiency, and operational improvement opportunities.



It demonstrates a practical data engineering workflow using Python, AWS services, SQL, and Power BI.



\## Architecture



Synthetic Data → Python Data Validation \& Cleaning → Amazon S3 → AWS Glue → Amazon Athena → Dimensional Data Warehouse → Power BI



\## Technologies Used



\- Python

\- Pandas

\- Amazon S3

\- AWS Glue

\- AWS Glue Data Catalog

\- Amazon Athena

\- SQL

\- Parquet

\- Power BI



\## Data Processing



The pipeline processes multiple datasets:



\- Orders

\- Deliveries

\- Delivery Attempts

\- Delivery Partners



Data quality checks identify missing values, duplicate records, and invalid records.



Invalid records are quarantined, while validated datasets are cleaned and prepared for downstream analytics.



\## AWS Data Pipeline



\### Amazon S3

Used as the central data lake storage layer for raw, processed, and curated datasets.



\### AWS Glue

Used for cataloging datasets and transforming processed CSV data into optimized Parquet format.



\### Amazon Athena

Used for serverless SQL analytics, performance analysis, and dimensional data modeling.



\## Data Warehouse



A dimensional model was created containing:



\- Fact Deliveries

\- Dimension Orders

\- Dimension Partners

\- Dimension Date



The model supports analytical queries and reporting across delivery performance, customers, cities, partners, and dates.



\## Power BI Dashboard



The interactive dashboard includes:



\- Delivery Overview

\- Delivery Success and Failure KPIs

