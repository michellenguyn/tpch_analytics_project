# 🎓 Snowflake Bootcamp Final Project
## International Business Data Analytics System (TPC-H)

## 1. Project Overview
This project focuses on building a modern Data Warehouse system using the TPC-H benchmark dataset. It implements a complete end-to-end pipeline on Snowflake, utilizing the Medallion Architecture, automated CDC (Change Data Capture), advanced security masking, and Snowpark Python analytics.

### 🏆 Key Features

1. **Medallion Architecture:** Data separation into Bronze (Raw), Silver (Enriched), and Gold (Business) layers.
2. **Automation:** Real-time data pipeline using Snowpipe, Streams, Tasks, and Stored Procedures.
3. **Security:** Role-Based Access Control (RBAC) and Masking Policies for PII protection.
4. **Analytics:** Customer RFM segmentation and trend analysis using Snowpark Python and UDFs.
5. **Visualizations:** Integrated Power BI with Snowflake for reports and dashboards.

---

## 2. Setup & Execution Guide

1. Initialize databases, schemas and roles

In file 01_database_stage_roles.sql, run following lines of SQL commands:

- 2-5: Create Roles TPCH_ADMIN, TPCH_DEVELOPER, TPCH_ANALYST, TPCH_VIEWER.
- 7-16: Create Database TPCH_ANALYTICS_DB and Schemas (STAGING, ANALYTICS, REPORTS, UDFS).
- 18-74: Grant privileges to roles.
- 90 - 186: Create raw tables.
- 188 - 318: Create Snowpipe for data auto-ingestion.

2. Create Streams, Stored Procedures and Tasks for CDC

- In file 02_medallion_data_pipeline_automation.sql, run lines 1-624 to create Streams, Stored Procedures and Tasks for CDC.

3. Load raw data

- Upload csv files into TPCH_DATA_STAGE.
- Run line 323-338 in file 01_database_stage_roles.sql to check auto-loading of data to tables.
- Run line 626-641 in file 02_medallion_data_pipeline_automation.sql to check streams of data from raw to silver and gold tables.

4. Data quality check

- Run file 03_data_quality_check.sql to check data quality (null, duplicate) and optimize queries.

5. Masking policies and secure data sharing

- Run file 04_masking_policies_secure_data_sharing.sql to set up masking policies and secure data sharing for PII (Email, Phone, SSN).

6. Analytics

- Run file 05_udfs.sql to create defined functions.
- Run file 05_snowpark.py:
  - Install packages
    ```
    pip install snowflake-snowpark-python matplotlib python-dotenv

    ```
  - Create .env file with configurations
    ```
    SNOWFLAKE_ACCOUNT=YOUR_SNOWFLAKE_ACCOUNT
    SNOWFLAKE_USER=YOUR_SNOWFLAKE_USER
    SNOWFLAKE_PASSWORD=YOUR_SNOWFLAKE_PASSWORD
    SNOWFLAKE_WAREHOUSE=YOUR_SNOWFLAKE_WAREHOUSE
    SNOWFLAKE_DATABASE=YOUR_SNOWFLAKE_DATABASE
    SNOWFLAKE_SCHEMA=YOUR_SNOWFLAKE_SCHEMA
    ```
  - Run file
    ```
    python 05_snowpark.py
    ```

---

## 4. Key Results

### 1. Medallion Data Architecture
The project successfully implemented a 3-layer data architecture to ensure data integrity and usability:

- Bronze Layer: Ingested 8 raw tables from the TPC-H dataset (Orders, Customer, Lineitem, etc.) into the staging area.

- Silver Layer: Performed data cleansing and enrichment. Added calculated business columns such as L_NET_PRICE (net revenue per item) and L_SHIP_DELAY_DAYS (shipping performance tracking).

- Gold Layer: Developed high-level Business Metric tables, including CUSTOMER_LTV (Customer Lifetime Value) and DAILY_SALES_SUMMARY for executive reporting.

### 2. Automation: Real-time Data Pipeline

- Continuous Ingestion with Snowpipe: Utilized Snowpipe to automatically load data into Bronze (Raw) tables as soon as files are uploaded to the internal stage.

- Change Data Capture (CDC) via Streams: Implemented Snowflake Streams on all Bronze tables to track row-level changes (Inserts, Updates and Deletes) in real-time.

- Modular Transformation via Stored Procedures: Developed Stored Procedures to encapsulate complex transformation logic.

- Orchestration via Tasks: Designed a directed acyclic graph (DAG) of Snowflake Tasks to orchestrate the execution flow.

### 3. Data Security & Governance
Implementing Masking Policies and RBAC (Role-Based Access Control) to protect PII (Personally Identifiable Information):

- TPCH_ADMIN: Full access to all raw and sensitive data for system auditing.

- TPCH_ANALYST: Restricted visibility; can only view the last 4 digits of SSN and partially masked Email addresses for analysis purposes.

- TPCH_VIEWER: Maximum restriction; all contact information and sensitive identifiers are fully redacted.

### 4. Analytics

- Snowpark (Python API): Utilized to perform advanced Customer RFM Segmentation and calculate monthly sales trends.

- User-Defined Functions (UDFs): Developed reusable SQL UDFs to standardize business logic across the warehouse.

---

## 6. Bonus

- Connected the Snowflake Gold layer to a BI tool (Power BI/Tableau).
- Visualized Insights:
  - Total Revenue, Total Orders and Total Customers
  - Total Orders and Total Customers by Nation
  - Total Revenue by Regions by Regions
  - Total Revenue by Year and Month