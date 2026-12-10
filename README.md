# AI-Powered Automated EDA

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analytics-150458?logo=pandas)
![DuckDB](https://img.shields.io/badge/DuckDB-Analytics-FFF000?logo=duckdb)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

## Overview

A modular exploratory data analysis platform designed to automate
data profiling, business analytics, data quality assessment,
natural-language queries and interactive visualization.

The project combines deterministic Python analytics with an
experimental local LLM integration using PandasAI and Ollama.

## Key Features

- Automated exploratory data analysis
- CSV upload and dataset inspection
- Natural-language analytics using rule-based processing
- Missing value and duplicate detection
- Automated statistical summaries
- Interactive Plotly and Chart.js visualizations
- Business performance analysis
- Pandas and DuckDB cross-validation
- Automated Markdown findings reports
- Reproducible synthetic dataset generation
- FastAPI REST API
- Experimental local LLM integration

## System Architecture

```mermaid
flowchart TD
    A[CSV Dataset] --> B[Data Processing]
    B --> C[Data Quality Validation]
    B --> D[Analytics Engine]
    D --> E[Pandas Analysis]
    D --> F[DuckDB Validation]
    D --> G[Experimental PandasAI Integration]
    G -.-> H[Ollama - Llama 3.2]
    E --> I[Visualization Engine]
    F --> J[Automated Reports]
    I --> K[FastAPI Dashboard]
    J --> K
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming |
| Pandas | Data manipulation and analytics |
| NumPy | Numerical operations |
| DuckDB | SQL analytics and metric validation |
| PandasAI | Experimental LLM analytics |
| Ollama | Local model hosting |
| Llama 3.2 3B | Natural-language model |
| FastAPI | REST API development |
| Uvicorn | Application server |
| Matplotlib | Statistical visualization |
| Plotly | Interactive charts |
| Chart.js | Frontend visualization |
| HTML, CSS, JavaScript | Dashboard interface |
| YData Profiling | Experimental automated profiling |
| SweetViz | Experimental EDA reporting |

## Project Structure

```text
ai-powered-automated-eda/
|
|-- src/
|   |-- ai_analysis/
|   |-- chart_generation/
|   |-- data_analyst/
|   |   |-- main.py
|   |   |-- csv_analyzer.py
|   |   |-- static/
|   |       |-- index.html
|   |       |-- app.js
|   |       |-- style.css
|   |-- pandas_ai/
|   |-- profiling/
|   |-- validation/
|   |-- visualization/
|
|-- scripts/
|   |-- generate_sample_data.py
|
|-- data/                 # Generated locally
|-- outputs/              # Generated locally
|-- tests/
|-- .gitignore
|-- README.md
```

## Synthetic Datasets

The project uses reproducible synthetic datasets generated with
a fixed random seed.

| Dataset | Records | Columns |
|---|---:|---:|
| Business Sales | 1,000 | 9 |
| Retail Orders | 1,000 | 10 |
| Indian Air Quality | 1,000 | 8 |
| Total | 3,000 | - |

These datasets are intended exclusively for demonstration,
development and testing.

## Business Analytics Results

The automated EDA pipeline produced the following results
using the synthetic business sales dataset.

| Metric | Result |
|---|---:|
| Total Transactions | 1,000 |
| Total Revenue | INR 38,835,352 |
| Average Transaction | INR 38,835.35 |
| High-Value Transactions | 487 |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Highest Revenue City | Delhi |
| Highest Revenue Category | Furniture |
| Highest Quantity Product | Laptop |

### Revenue by Category

| Category | Revenue (INR) |
|---|---:|
| Furniture | 19,577,510 |
| Electronics | 19,257,842 |

### Top Five Cities by Revenue

| City | Revenue (INR) |
|---|---:|
| Delhi | 7,073,191 |
| Pune | 6,649,232 |
| Bengaluru | 6,496,147 |
| Mumbai | 6,399,325 |
| Chennai | 6,366,124 |

## Generated Reports

The automated EDA pipeline generates:

- Data quality report
- Summary statistics
- Revenue by city
- Revenue by category
- Quantity sold by product
- Automated business findings
- Four analytical charts

Generated reports are stored locally in the outputs directory.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/harsh0416-P/ai-powered-automated-eda.git
cd ai-powered-automated-eda
```

### 2. Create a Virtual Environment

Python 3.11 is recommended.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Core Dependencies

```bash
python -m pip install numpy==1.26.4 pandas==1.5.3 pandasai==2.3.2 pyyaml matplotlib seaborn plotly duckdb fastapi uvicorn python-multipart
```

```bash
python -m pip check
```

### 4. Generate Sample Data

```bash
python scripts/generate_sample_data.py
```

### 5. Configure Ollama

Install Ollama from https://ollama.com/ and download the model.

```bash
ollama pull llama3.2:3b
```

Verify the available models:

```bash
ollama list
```

## Running the Project

### Automated Business EDA

```bash
python src/ai_analysis/main.py
```

### Air Quality Analysis

```bash
python src/pandas_ai/reliable_analysis.py
```

### Manual Retail Validation

```bash
python src/validation/manual_validation.py
```

### Interactive Dashboard

```bash
python -m uvicorn main:app --app-dir src/data_analyst --host 127.0.0.1 --port 8002
```

Open the application:

http://127.0.0.1:8002

Interactive API documentation:

http://127.0.0.1:8002/docs

The dashboard frontend has been recovered but end-to-end
browser testing remains pending.

## Example Natural-Language Queries

- How many rows are in the dataset?
- How many columns are available?
- What is the total sales?
- What is the average sales?
- Which city has the highest sales?
- Which category has the highest sales?
- How many unique orders are there?
- Show missing values.
- Show sales by city bar chart.
- Show sales by category pie chart.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Dashboard interface |
| GET | /health | Application health |
| POST | /cia/upload-csv | Upload CSV dataset |
| GET | /cia/dataset-info/{session_id} | Dataset information |
| POST | /cia/analyze | Analyze a question |
| GET | /docs | Interactive API documentation |

## Testing and Validation

| Test | Result |
|---|---|
| Python syntax compilation | Passed |
| Synthetic data generation | Passed |
| Automated business EDA | Passed |
| Air quality analysis | 10 questions completed |
| Manual retail validation | Completed |
| Pandas vs DuckDB metric validation | Passed |
| Deterministic natural-language tests | 8/8 Passed |
| Interactive chart generation | Passed |
| Ollama connectivity | Passed |
| PandasAI imports | Passed |
| Dependency consistency | Passed |
| End-to-end dashboard testing | Pending |
| LLM response accuracy | Pending |
| Automated profiling modules | Pending |

## Security and Limitations

- The application is intended for local development.
- Use only trusted or synthetic datasets.
- Unrestricted LLM-generated code execution is not considered safe.
- The experimental AI fallback should remain disabled until
  execution isolation and security validation are implemented.
- Authentication and session expiration are not implemented.
- Generated datasets, credentials, caches and logs are excluded
  from version control.
- Synthetic results do not represent actual business performance.
- Experimental profiling and chart-generation modules require
  additional dependency and integration testing.

## Future Enhancements

- Secure LLM execution sandbox
- AI response accuracy evaluation
- Automated profiling integration
- Streamlit dashboard integration
- Advanced anomaly detection
- Multi-dataset analysis
- Persistent dataset sessions
- Authentication and authorization
- Docker containerization
- CI/CD automation
- Cloud deployment

## Skills Demonstrated

- Exploratory Data Analysis
- Data Engineering
- Business Intelligence
- Data Quality Validation
- SQL Analytics
- Natural-Language Processing
- Local LLM Integration
- REST API Development
- Data Visualization
- Full-Stack Analytics Applications
- Software Testing
- Technical Documentation

## Author

**Harsh Sanchaniya**

M.Sc. Data Science | Aspiring AI Engineer

- GitHub: https://github.com/harsh0416-P
- LinkedIn: https://www.linkedin.com/in/harsh-sanchaniya-10310b3a2/
- Portfolio: https://harsh-portfolio-sigma-bay.vercel.app/

---

Built as a data analytics and AI engineering portfolio project.
