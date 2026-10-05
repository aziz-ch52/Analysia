# 🔎   Analysia

> **AI-powered diagnostic analytics platform that helps you understand why your data changed.**

Data Detective is a web-based analytics platform designed to go beyond traditional dashboards.

Instead of only showing **what happened**, Data Detective analyzes uploaded datasets, detects trends and anomalies, identifies key contributors, and helps users investigate **why a business metric changed**.

---

## 🎯 Project Concept

Traditional dashboards answer:

> **What happened?**

Data Detective aims to answer:

> **Why did it happen?**

A typical workflow looks like:

```text
Upload Dataset
      ↓
Data Profiling
      ↓
Data Quality Check
      ↓
Data Cleaning
      ↓
KPI Detection
      ↓
Trend Analysis
      ↓
Anomaly Detection
      ↓
Correlation Analysis
      ↓
Segmentation
      ↓
Contribution Analysis
      ↓
Root-Cause Candidates
      ↓
AI Explanation
      ↓
Recommended Investigation
```

The platform is designed around a **Data First → AI Second** principle.

The analytics engine performs the actual calculations, while AI helps explain the verified analytical results in business-friendly language.

---

# 🛠️ Tools & Technologies

## 🎨 Frontend

The website interface will be built using:

| Technology               | Purpose                       |
| ------------------------ | ----------------------------- |
| **HTML5**                | Website structure             |
| **CSS3**                 | Styling and responsive design |
| **JavaScript (ES6+)**    | Frontend logic                |
| **Tailwind CSS**         | Modern UI styling             |
| **Chart.js / Plotly.js** | Data visualization            |
| **Lucide Icons**         | Interface icons               |

### Frontend Responsibilities

* Dataset upload
* Dashboard interface
* KPI cards
* Charts
* Analysis results
* Investigation workspace
* AI explanations
* User interaction
* Responsive design

---

# ⚙️ Backend

The backend will be developed using Python.

| Technology     | Purpose               |
| -------------- | --------------------- |
| **Python**     | Core backend language |
| **FastAPI**    | REST API framework    |
| **Pydantic**   | Data validation       |
| **SQLAlchemy** | Database ORM          |
| **Alembic**    | Database migrations   |
| **Uvicorn**    | ASGI server           |

### Backend Responsibilities

* API management
* Dataset processing
* User authentication
* Analysis requests
* Database communication
* Analytics orchestration
* AI integration
* Report generation

---

# 📊 Data Analytics & Data Science

The analytics engine is the core of Data Detective.

| Technology       | Purpose                                |
| ---------------- | -------------------------------------- |
| **Pandas**       | Data manipulation and analysis         |
| **NumPy**        | Numerical computing                    |
| **SciPy**        | Statistical analysis                   |
| **Scikit-learn** | Machine learning and anomaly detection |
| **Statsmodels**  | Statistical and time-series analysis   |
| **DuckDB**       | Analytical SQL on files                |
| **Polars**       | High-performance dataframe processing  |

### Analytics Capabilities

The analytics engine is planned to support:

* Data profiling
* Missing-value detection
* Duplicate detection
* Outlier detection
* KPI calculations
* Trend analysis
* Time-series analysis
* Anomaly detection
* Correlation analysis
* Segmentation
* Contribution analysis
* Root-cause candidate generation
* Forecasting

---

# 🧠 AI / Generative AI

Data Detective will use a provider-independent AI architecture.

Potential AI providers:

* **Google Gemini**
* **OpenAI**
* **Anthropic Claude**

AI will be used for:

* Explaining analytical findings
* Summarizing insights
* Business interpretation
* Investigation recommendations
* Natural-language analytics
* Report generation
* Conversational data analysis

### AI Architecture

```text
User
  ↓
Dataset
  ↓
Analytics Engine
  ↓
Verified Analytical Results
  ↓
AI Context Layer
  ↓
LLM Provider
  ↓
Business-Friendly Explanation
```

### Important Principle

> **AI should explain the analysis, not invent the analysis.**

Numerical calculations, statistical tests, KPI calculations, and analytical evidence should come from deterministic analytics code.

AI receives verified context and converts it into understandable explanations.

---

# 🗄️ Database

### PostgreSQL

PostgreSQL will be used as the primary application database.

It will store information such as:

* Users
* Projects
* Datasets
* Dataset versions
* Analysis runs
* KPIs
* Insights
* Investigations
* Reports
* Settings
* Audit logs

Supporting technologies:

* SQLAlchemy
* Alembic

---

# 📁 File Processing

Data Detective will support common analytical file formats.

```text
.csv
.xlsx
.xls
.json
.parquet
```

Technologies:

| Technology   | Purpose              |
| ------------ | -------------------- |
| **Pandas**   | CSV/data processing  |
| **OpenPyXL** | Excel processing     |
| **PyArrow**  | Parquet processing   |
| **JSON**     | JSON data processing |

---

# ⚡ Background Processing

For large datasets and long-running operations:

* **Redis**
* **Celery**

Background processing can be used for:

* Large dataset analysis
* Data cleaning
* Statistical calculations
* Anomaly detection
* Report generation
* AI processing

Architecture:

```text
User Request
     ↓
FastAPI
     ↓
Task Queue
     ↓
Redis
     ↓
Celery Worker
     ↓
Analytics / AI Processing
     ↓
Database
     ↓
Frontend
```

---

# 📈 Data Visualization

Planned visualization technologies:

* **Chart.js**
* **Plotly.js**

Possible visualizations:

* KPI cards
* Line charts
* Bar charts
* Area charts
* Scatter plots
* Histograms
* Box plots
* Heatmaps
* Contribution charts
* Trend charts
* Anomaly markers
* Root-cause trees

---

# 🔐 Authentication & Security

Planned security technologies and practices:

* JWT authentication
* OAuth 2.0
* Password hashing
* Role-Based Access Control
* HTTPS
* API validation
* File validation
* Rate limiting
* Audit logging
* Environment variables for secrets

Sensitive credentials should never be committed to GitHub.

---

# 🧪 Testing

## Backend Testing

* **Pytest**
* **HTTPX**
* **FastAPI TestClient**

## Frontend Testing

* **Vitest**
* **JavaScript testing utilities**

## API Testing

* **Postman**
* **Swagger / OpenAPI**

## Analytics Testing

Special testing will be performed for:

* KPI calculations
* Statistical calculations
* Anomaly detection
* Contribution analysis
* Data cleaning
* Missing values
* Duplicate handling
* Edge cases

---

# 🚀 DevOps & Deployment

| Tool               | Purpose                         |
| ------------------ | ------------------------------- |
| **Git**            | Version control                 |
| **GitHub**         | Source code management          |
| **Docker**         | Containerization                |
| **Docker Compose** | Local multi-service environment |
| **GitHub Actions** | CI/CD                           |
| **Nginx**          | Reverse proxy                   |

Possible deployment platforms:

* AWS
* Google Cloud
* Azure
* Render
* Railway
* Cloudflare

---

# 🏗️ System Architecture

```text
                         ┌──────────────────────┐
                         │        USER          │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │      WEBSITE         │
                         │ HTML / CSS / JS      │
                         │ Tailwind / Charts    │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │       FASTAPI        │
                         │       BACKEND        │
                         └──────────┬───────────┘
                                    │
                 ┌──────────────────┼──────────────────┐
                 │                  │                  │
                 ▼                  ▼                  ▼
        ┌────────────────┐  ┌──────────────┐  ┌──────────────┐
        │    ANALYTICS   │  │  PostgreSQL  │  │ Redis/Celery │
        │     ENGINE     │  │   Database   │  │ Background   │
        │                │  │              │  │    Jobs      │
        └───────┬────────┘  └──────────────┘  └──────────────┘
                │
                ▼
        ┌────────────────┐
        │   AI CONTEXT   │
        │     LAYER      │
        └───────┬────────┘
                │
                ▼
        ┌─────────────────────┐
        │   AI PROVIDERS      │
        │ Gemini / OpenAI /   │
        │ Claude              │
        └─────────────────────┘
```

---

# 📂 Project File Structure

```text
data-detective/
│
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
├── docker-compose.yml
│
├── docs/
│   ├── PRD.md
│   ├── SRS.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE.md
│   ├── API.md
│   ├── ANALYTICS.md
│   ├── AI.md
│   └── ROADMAP.md
│
├── frontend/
│   │
│   ├── index.html
│   │
│   ├── pages/
│   │   ├── dashboard.html
│   │   ├── upload.html
│   │   ├── analysis.html
│   │   ├── investigation.html
│   │   ├── insights.html
│   │   └── settings.html
│   │
│   ├── css/
│   │   ├── style.css
│   │   ├── dashboard.css
│   │   └── responsive.css
│   │
│   ├── js/
│   │   ├── app.js
│   │   ├── api.js
│   │   ├── upload.js
│   │   ├── dashboard.js
│   │   ├── analysis.js
│   │   ├── investigation.js
│   │   ├── charts.js
│   │   └── utils.js
│   │
│   └── assets/
│       ├── images/
│       ├── icons/
│       └── fonts/
│
├── backend/
│   │
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── datasets.py
│   │   │   ├── analysis.py
│   │   │   ├── insights.py
│   │   │   ├── investigation.py
│   │   │   └── reports.py
│   │   │
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── core/
│   │   └── utils/
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
│
├── analytics/
│   │
│   ├── profiling/
│   │   └── profiler.py
│   │
│   ├── cleaning/
│   │   ├── missing_values.py
│   │   ├── duplicates.py
│   │   └── outliers.py
│   │
│   ├── metrics/
│   │   └── kpi_engine.py
│   │
│   ├── trends/
│   │   └── trend_analysis.py
│   │
│   ├── anomalies/
│   │   ├── zscore.py
│   │   ├── iqr.py
│   │   ├── mad.py
│   │   └── isolation_forest.py
│   │
│   ├── correlation/
│   │   └── correlation_engine.py
│   │
│   ├── segmentation/
│   │   └── segmentation_engine.py
│   │
│   ├── contribution/
│   │   └── contribution_engine.py
│   │
│   ├── root_cause/
│   │   ├── root_cause_engine.py
│   │   ├── root_cause_tree.py
│   │   └── hypothesis.py
│   │
│   └── forecasting/
│       └── forecast_engine.py
│
├── ai/
│   │
│   ├── providers/
│   │   ├── gemini.py
│   │   ├── openai.py
│   │   └── claude.py
│   │
│   ├── context/
│   │   ├── dataset_context.py
│   │   └── analytics_context.py
│   │
│   ├── prompts/
│   │   ├── explanation.py
│   │   ├── investigation.py
│   │   └── analyst.py
│   │
│   └── ai_service.py
│
├── workers/
│   ├── celery_app.py
│   └── tasks/
│       ├── analytics_tasks.py
│       ├── dataset_tasks.py
│       └── ai_tasks.py
│
├── database/
│   ├── migrations/
│   ├── seeds/
│   └── schema.sql
│
├── datasets/
│   ├── sample/
│   └── generated/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── analytics/
│   ├── api/
│   └── ai/
│
├── scripts/
│   ├── setup.py
│   └── generate_dataset.py
│
└── .github/
    └── workflows/
        ├── tests.yml
        └── deploy.yml
```

---

# 🔄 Development Workflow

The project will be developed in this order:

```text
1. Documentation
        ↓
2. UI Wireframe
        ↓
3. Database Design
        ↓
4. FastAPI Backend
        ↓
5. Calculation Engine
        ↓
6. Website Interface
        ↓
7. Analytics Engine
        ↓
8. AI Integration
        ↓
9. OCR Integration
        ↓
10. Testing
        ↓
11. Deployment
```

---

# 🎯 Recommended MVP Stack

The first version should remain focused.

```text
Frontend
├── HTML
├── CSS
├── JavaScript
├── Tailwind CSS
└── Chart.js / Plotly.js

Backend
├── Python
├── FastAPI
└── Pydantic

Analytics
├── Pandas
├── NumPy
├── SciPy
└── Scikit-learn

Database
└── PostgreSQL

AI
├── Google Gemini
├── OpenAI
└── Claude

Infrastructure
├── Git
├── GitHub
└── Docker
```

Additional technologies such as Redis, Celery, cloud storage, advanced ML, OCR, and forecasting can be introduced as the platform grows.

---

# 🔮 Future Technologies

For future versions, Data Detective may integrate:

```text
DuckDB
Polars
Apache Airflow
dbt
Apache Kafka
Apache Spark
Databricks
Snowflake
BigQuery
Cloud Platforms
Advanced ML
Causal Inference
OCR
Real-Time Monitoring
```

These technologies are **not required for the initial MVP**.

---

# 📌 Core Technology Philosophy

```text
             RAW DATA
                 ↓
          DATA PROFILING
                 ↓
          DATA QUALITY
                 ↓
            ANALYTICS
                 ↓
             EVIDENCE
                 ↓
        ROOT-CAUSE CANDIDATES
                 ↓
          AI EXPLANATION
                 ↓
          INVESTIGATION
                 ↓
             DECISION
```

> **Data first. AI second.**

The system should always prioritize reliable calculations, transparent evidence, and explainable analytical results.

---

## 📄 Project Status

🚧 **Currently in Development**

Data Detective is being developed as a portfolio-grade analytics platform with the potential to evolve into a production-ready analytics SaaS application.

---

## 👨‍💻 Developer

**Aziz**

BCA Student
Data Analytics → Data Engineering

---

## ⭐ Project Philosophy

> **Don't just see what happened. Find out why.**
