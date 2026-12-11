# Marketing Ads ELT Pipeline

An end-to-end **Marketing Analytics Engineering** pipeline designed to extract, load, and unify advertising performance data (Google Ads & Meta Ads) with CRM lead conversions into **Google BigQuery** for automated BI reporting in **Looker Studio**.

## 📐 Architecture Overview

```mermaid
graph LR
    A[Synthetic Marketing Data<br/>Google Ads / Meta Ads / CRM] -->|Python Extraction| B[(Google BigQuery<br/>Raw Layer)]
    B -->|SQL Transformations<br/>Cleaning & Attribution| C[(Google BigQuery<br/>Analytics Marts)]
    C -->|Live Connection| D[Looker Studio<br/>Executive Dashboard]
```

## 🎯 Business Problem Solved

Marketing teams often struggle with fragmented data across ad platforms and CRM systems—facing inconsistent campaign naming conventions, mismatched date formats, and unattributed leads. This pipeline automates data ingestion and standardizes business metrics (**CPA**, **ROAS**, and **Lead-to-Appointment conversion rates**) in a centralized cloud data warehouse.

## 📂 Project Structure

```text
marketing-ads-elt-pipeline/
├── data/
│   └── raw/                  # Generated raw CSV datasets (Google Ads, Meta Ads, CRM)
├── src/
│   └── generate_mock_data.py # Synthetic data generator simulating real-world data quality issues
├── sql/                      # BigQuery SQL transformation scripts (Staging & Marts)
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Roadmap & Progress

- [x] **Phase 1: Synthetic Data Generation** — Python script simulating 90 days of multi-channel ad spend and CRM funnel outcomes with realistic data inconsistencies.
- [x] **Phase 2: Cloud Ingestion (EL)** — Python loader pushing raw datasets into Google BigQuery Sandbox.
- [x] **Phase 3: Data Modeling (T)** — Modular SQL transformations (`CTEs`, `WINDOW FUNCTIONS`) to clean campaign names, unify date formats, and join ad spend with CRM conversions.
- [ ] **Phase 4: BI Visualization** — Interactive Looker Studio report connected to the final BigQuery mart.

## 🛠️ Setup & Local Execution

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Jeanramosa/marketing-ads-elt-pipeline.git](https://github.com/Jeanramosa/marketing-ads-elt-pipeline.git)
   cd marketing-ads-elt-pipeline
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate raw datasets:**
   ```bash
   python src/generate_mock_data.py
   ```