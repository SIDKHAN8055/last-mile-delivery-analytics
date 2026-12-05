\# Last-Mile Delivery Analytics Pipeline



An end-to-end data engineering and analytics project that transforms raw last-mile delivery data into structured datasets, analytical insights, and interactive business dashboards.



\## Project Overview



This project analyzes last-mile delivery operations to understand delivery success, failure patterns, city-level performance, delivery partner efficiency, and operational improvement opportunities.



It demonstrates a practical data engineering workflow using Python, AWS services, SQL, dimensional modeling, and Power BI.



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

\- Apache Parquet

\- Power BI



\## Data Processing



The pipeline processes four datasets:



\- Orders

\- Deliveries

\- Delivery Attempts

\- Delivery Partners



Data quality checks identify missing values, duplicate records, and invalid records.



Invalid records are quarantined, while validated datasets are cleaned and prepared for downstream analytics.



\### Data Quality



\- Duplicate record detection

\- Missing value validation

\- Invalid record identification

\- Quarantine handling

\- Cleaned dataset generation



\## AWS Data Pipeline



\### Amazon S3



Used as the central data lake storage layer for raw, processed, and curated datasets.



\### AWS Glue



Used for cataloging datasets and transforming processed CSV data into optimized Parquet format.



\### AWS Glue Data Catalog



Maintains metadata and table definitions for datasets used in analytics.



\### Amazon Athena



Used for serverless SQL analytics, performance analysis, and dimensional data modeling.



\## Data Warehouse



A dimensional model was created containing:



\- Fact Deliveries

\- Dimension Orders

\- Dimension Partners

\- Dimension Date



The warehouse supports analytical queries across delivery performance, cities, partners, order values, and dates.



\## Power BI Dashboard



The Power BI report provides interactive analysis of delivery performance and operational efficiency.



\### Delivery Overview



Key dashboard metrics and visualizations include:



\- Total deliveries

\- Delivered and failed deliveries

\- Delivery success and failure rates

\- City-level failure analysis

\- Delivery partner performance

\- Monthly delivery trends

\- Average delivery duration

\- Delivery status distribution

\- Interactive city and partner filters



!\[Delivery Overview](screenshots/Delivery\_Overview.png)



\### Business Insights



The business insights report highlights operational findings and recommended actions based on the analytics.



!\[Business Insights](screenshots/Business\_Insights.png)



\## Key Business Findings



\- Overall delivery success rate: \*\*85.08%\*\*

\- Overall delivery failure rate: \*\*9.73%\*\*

\- Mumbai recorded the highest city-level failure rate at \*\*10.53%\*\*

\- Delhi recorded a failure rate of \*\*9.95%\*\*

\- Approximately \*\*63.7% of delivery records involved multiple attempts\*\*



These findings help identify geographic performance variations and potential operational inefficiencies.



\## Business Recommendations



\- Improve first-attempt delivery success through customer confirmation and address validation.

\- Prioritize operational improvement in cities with higher delivery failure rates.

\- Monitor delivery partner performance and identify opportunities for targeted interventions.

\- Analyze repeated delivery attempts to reduce operational workload and delivery costs.



\## Project Objective



The objective of this project is to demonstrate an end-to-end data engineering workflow, from raw data generation and validation to cloud-based processing, dimensional modeling, SQL analytics, and business intelligence reporting.



It showcases how data engineering and analytics can transform operational delivery data into actionable business insights.



\## Author



\*\*SIDKHAN8055\*\*



GitHub: https://github.com/SIDKHAN8055



