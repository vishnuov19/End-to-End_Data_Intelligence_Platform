# End-to-End Data Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/API-FastAPI-green)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Power BI](https://img.shields.io/badge/Analytics-Power_BI-yellow)
![CI](https://github.com/vishnuov19/Data-intelligence-platform/actions/workflows/ci.yml/badge.svg?branch=master)

An end-to-end data platform that ingests product data from a REST API, transforms and validates it using Python, stores it in MySQL, exposes analytical endpoints through FastAPI, and visualizes insights using Power BI.

## Overview

This project demonstrates a complete data workflow, from API-based data ingestion to analytics and visualization, following modular development, data quality validation, API development, containerization, and automated testing practices.

The platform retrieves product data from the DummyJSON API, performs data cleaning and validation, loads the processed data into MySQL, and makes the data accessible through REST APIs and an interactive Power BI dashboard.

## Architecture

```mermaid
flowchart TD
    A[DummyJSON REST API] --> B[Python ETL Pipeline]
    B --> C[Data Extraction]
    C --> D[Data Cleaning and Validation]
    D --> E[Processed CSV]
    D --> F[MySQL Database]
    F --> G[FastAPI REST API]
    F --> H[Power BI Dashboard]
    G --> I[Analytics Endpoints]
    J[Pytest] --> K[GitHub Actions CI]
    L[Docker] --> G
```

## Key Features

- **API Data Ingestion:** Extracts product data from an external REST API using pagination.
- **ETL Pipeline:** Implements extraction, transformation, and loading using Python and Pandas.
- **Data Cleaning & Validation:** Handles missing values, invalid prices, empty text fields, and duplicate records.
- **MySQL Integration:** Stores processed data in a relational database.
- **REST API:** Provides endpoints for product data and analytical summaries using FastAPI.
- **Data Analytics:** Generates category-level metrics and summary statistics.
- **Power BI Dashboard:** Interactive visualization of product insights and pricing trends.
- **Docker Containerization:** Containerizes the API for consistent deployment.
- **Automated Testing:** Uses Pytest to validate ETL functionality and API behavior.
- **CI Automation:** GitHub Actions executes automated tests on repository pushes and pull requests.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.12 |
| Data Processing | Pandas |
| Data Source | DummyJSON REST API |
| Database | MySQL 8 |
| Database Integration | SQLAlchemy, PyMySQL |
| Backend | FastAPI |
| API Server | Uvicorn |
| Analytics & Visualization | Power BI, DAX |
| Testing | Pytest, HTTPX |
| Containerization | Docker, Docker Compose |
| CI | GitHub Actions |
| Version Control | Git, GitHub |

## ETL Pipeline

### 1. Extraction

- Fetches product records from the DummyJSON API.
- Uses pagination to retrieve the complete dataset.
- Stores raw data as JSON.

### 2. Transformation

- Selects required fields: `id`, `title`, `category`, and `price`.
- Removes whitespace from text fields.
- Converts prices into numeric values.
- Rejects records with missing required fields.
- Removes invalid and negative prices.
- Removes duplicate product IDs.

### 3. Loading

- Saves the cleaned dataset as CSV.
- Loads the processed records into MySQL.
- Makes the data available for API queries and dashboard reporting.

## Project Structure

```text
data-intelligence-platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── src/
│   ├── api/
│   │   ├── main.py
│   │   └── routes.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   └── test_connection.py
│   │
│   └── etl/
│       └── pipeline.py
│
├── tests/
│   ├── test_api.py
│   ├── test_etl.py
│   └── test_health.py
│
├── powerbi/
│   └── Product_Intelligence_Dashboard.pbix
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── SqlQuery.sql
└── README.md
```

## Dashboard

The Power BI dashboard provides an interactive overview of the product dataset.

### KPIs

- Total Products
- Total Categories
- Average Product Price
- Maximum Product Price

### Visualizations

- Product Distribution by Category
- Average Price by Category
- Top 10 Most Expensive Products
- Product Price Distribution
- Category and Product Filters

> Dashboard screenshots can be added here to showcase the visual analytics.

## API Endpoints

The platform provides the following REST endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/products?limit=20` | Retrieve products |
| GET | `/analytics/summary` | Overall analytical summary |
| GET | `/analytics/categories` | Category-wise analytics |

### Sample API Response

**GET `/analytics/summary`**

```json
{
  "total_products": 194,
  "total_categories": 24,
  "average_price": 1570.1,
  "maximum_price": 36999.99
}
```

## Getting Started

### Prerequisites

- Python 3.12
- MySQL 8
- Git
- Docker Desktop (for containerized execution)

### 1. Clone the Repository

```bash
git clone https://github.com/vishnuov19/Data-intelligence-platform.git
cd Data-intelligence-platform
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create the database:

```sql
CREATE DATABASE data_intelligence;
```

Create a `.env` file in the project root:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/data_intelligence
```

Replace `YOUR_PASSWORD` with your MySQL password.

### 5. Run the ETL Pipeline

```bash
python -m src.etl.pipeline
```

This extracts product data, cleans and validates it, generates CSV output, and loads it into MySQL.

### 6. Start the FastAPI Application

```bash
python -m uvicorn src.api.main:app --reload
```

API base URL:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 7. Run Automated Tests

```bash
python -m pytest -v
```

## Docker Deployment

The API can be containerized using Docker Compose.

Configure `.env.docker` with your database connection:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@host.docker.internal:3306/data_intelligence
```

Build and start the container:

```bash
docker compose build
docker compose up -d
```

Verify running containers:

```bash
docker compose ps
```

Check the API:

```text
http://localhost:8000/health
```

Stop the container:

```bash
docker compose down
```

## Continuous Integration

GitHub Actions automates the testing workflow.

The CI pipeline:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Starts a MySQL service.
5. Initializes a test database.
6. Runs automated tests using Pytest.

The workflow is triggered by pushes and pull requests to the `master` and `main` branches.

## Data Source

- [DummyJSON Products API](https://dummyjson.com/products)

The dataset is used for demonstrating API ingestion, ETL processing, relational storage, analytics, and visualization.

## Future Enhancements

- Incremental data loading and upsert strategies.
- Scheduled ETL pipeline execution.
- Cloud deployment on Azure.
- Data quality monitoring and logging enhancements.
- API authentication and rate limiting.
- Additional analytical metrics and dashboard improvements.

## Author

**Vishnu O V**

MCA Graduate | Data Engineering | Data Analytics | Python Development

- GitHub: [@vishnuov19](https://github.com/vishnuov19)
- Project Repository: [Data Intelligence Platform](https://github.com/vishnuov19/Data-intelligence-platform)

---

*Built as a hands-on portfolio project to demonstrate data engineering, backend development, analytics, containerization, and CI practices.*