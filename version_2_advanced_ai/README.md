# Customer Intelligence & Sales Analytics Dashboard

Version 2 turns the beginner Customer Order Analyzer into a local-first analytics dashboard for small-business order data.

## What It Does

- Loads CSV and Excel order files.
- Includes a built-in example dataset matching the beginner version.
- Validates required columns and row-level data quality.
- Preserves duplicate rows by default, while warning when duplicates are detected.
- Accepts zero-dollar orders with a warning.
- Rejects negative prices.
- Calculates customer, revenue, product, category, and cross-category analytics.
- Provides configurable customer segmentation thresholds.
- Generates deterministic executive insights from computed metrics only.
- Exports cleaned data, analytical CSV tables, a multi-sheet Excel workbook, and a text executive report.

## Required Input Columns

```text
customer
product
price
category
```

## Optional Input Columns

```text
order_id
order_date
quantity
region
```

The application works with only the four required columns. Optional columns unlock date, quantity, and region-aware behavior.

## Architecture Decisions

- `app.py` owns the Streamlit UI only.
- `src/customer_intelligence/data` owns loading, validation, and cleaning.
- `src/customer_intelligence/analytics` owns deterministic business calculations.
- `src/customer_intelligence/reporting` owns exports and reports.
- `src/customer_intelligence/visualization` owns Plotly charts.
- `src/customer_intelligence/ai` is a placeholder interface for future optional LLM providers and performs no external calls.
- The beginner version remains a read-only functional baseline.

## Setup With Conda And PowerShell

From the repository root:

```powershell
conda activate customer-orders
cd version_2_advanced_ai
pip install -r requirements.txt
```

Alternatively, update the environment from the included file:

```powershell
conda env update -n customer-orders -f environment.yml
```

## Run The App

```powershell
conda activate customer-orders
cd version_2_advanced_ai
streamlit run app.py
```

## Run Tests

```powershell
conda activate customer-orders
cd version_2_advanced_ai
pytest
```

## Beginner Compatibility

The built-in example dataset reproduces the beginner results:

- 8 customers
- 19 orders
- 3 categories
- 14 unique products
- Total revenue of 667.00
- Electronics revenue of 245.00
- Clothing revenue of 235.00
- Home Essentials revenue of 187.00
- Alice, Grace, and Diana as the top three customers
- T-Shirt as the most frequently purchased product with 3 purchases

## Deployment Notes

This version is local-first. Possible future deployment paths include Streamlit Community Cloud, an internal server, or a containerized app, but no cloud resources are created by this project.

## Optional Future AI Provider

The current app uses deterministic insights only. A future LLM provider may be added by implementing the `InsightsProvider` protocol in `src/customer_intelligence/ai/insights.py`.

Rules for any future provider:

- The core app must work without an API key.
- Secrets must come from environment variables.
- Raw uploaded data should not be sent by default.
- Only validated analytical results may be used as context.
- Generated text must never alter calculated metrics.
