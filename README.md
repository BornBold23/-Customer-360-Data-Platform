# Customer 360 Data Platform

An end-to-end batch data engineering project that processes e-commerce customer interaction data and generates customer-level analytics.

## Project Overview

This project demonstrates how raw e-commerce event data can be transformed into clean, structured, and analytics-ready data using Python, Polars, and PostgreSQL.

It simulates a customer data processing workflow inspired by the customer engagement and MarTech domain.

## Architecture

Raw CSV Data  
↓  
Data Inspection  
↓  
Data Cleaning and Deduplication  
↓  
Data Quality Validation  
↓  
Data Analysis  
↓  
PostgreSQL Data Loading  
↓  
Customer 360 Summary  
↓  
SQL Analytics

## Technologies Used

- Python
- Polars
- PostgreSQL
- SQL
- Psycopg
- Python-dotenv
- Git and GitHub

## Key Features

- Processes millions of e-commerce interaction records.
- Identifies and quarantines records with negative prices.
- Handles missing values.
- Removes duplicate records.
- Performs data quality checks.
- Generates product, brand, customer, and revenue insights.
- Loads cleaned data into PostgreSQL.
- Creates customer-level summary profiles.
- Automates pipeline execution.
- Maintains pipeline logs.
- Includes data validation tests.

## Dataset Information

The project uses e-commerce event data containing:

- Event timestamp
- Event type
- Product ID
- Category ID
- Category code
- Brand
- Price
- User ID
- User session

Supported event types include views, cart additions, cart removals, and purchases.

## Data Processing Results

| Metric | Result |
|---|---:|
| Raw records | 4,102,283 |
| Invalid price records | 20 |
| Valid records before deduplication | 4,102,263 |
| Duplicate copies removed | 213,155 |
| Final cleaned records | 3,889,108 |
| Customer profiles generated | 399,664 |

## Database Design

### customer_events

Stores cleaned customer interaction events.

### customer_360_summary

Stores aggregated customer-level information, including:

- Total views
- Total cart additions
- Total purchases
- Total spending
- Average purchase value
- Active days
- Last activity
- Customer segment
- Purchase frequency

## SQL Analytics

The project includes SQL queries for:

- Top customers by spending
- Revenue by brand
- Monthly revenue trends
- Product performance
- Customer segmentation
- Purchase frequency
- Customer engagement
- Customer-level cart abandonment approximation
- Preferred brand analysis

## Project Structure

```text
Customer_360_Data_Platform/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── quarantine/
│
├── docs/
├── notebooks/
├── sql/
│   └── analytics_queries.sql
│
├── src/
│   ├── data_inspection.py
│   ├── data_cleaning.py
│   ├── data_quality.py
│   ├── data_analysis.py
│   ├── pipeline_summary.py
│   ├── db_connection.py
│   ├── create_table.py
│   ├── load_data.py
│   ├── create_customer_summary.py
│   └── main.py
│
├── tests/
│   └── test_pipeline.py
│
├── logs/
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/BornBold23/Customer-360-Data-Platform.git
cd Customer-360-Data-Platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=customer_360
DB_USER=postgres
DB_PASSWORD=your_password
```

### 6. Prepare the database

Create a PostgreSQL database named `customer_360` and create the required `customer_events` table using:

```bash
python src/create_table.py
```

Place the source dataset at:

```text
data/raw/events.csv
```

### 7. Execute the pipeline

```bash
python src/main.py
```

### 8. Run validation tests

```bash
python tests/test_pipeline.py
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Building batch ETL pipelines.
- Processing large datasets using Polars.
- Implementing data quality checks.
- Writing analytical SQL queries.
- Working with PostgreSQL.
- Automating pipeline execution.
- Logging and error handling.
- Validating data processing results.

## Disclaimer

This is an independent learning project using e-commerce event data. It is inspired by customer engagement and MarTech use cases but does not represent the internal systems, data, or architecture of any specific company.