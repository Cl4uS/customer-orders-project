# Customer Order Analytics Project

This repository demonstrates two approaches to building a customer order analysis application with Python.

The project begins with a manually developed beginner version focused on Python fundamentals, followed by an advanced AI-assisted version built with Codex.

## Project Versions

### Version 1 — Beginner

Location:

```text
version_1_beginner/
```

This version was written manually to practice core Python concepts.

It is presented as a **step-by-step teaching notebook**:

```text
version_1_beginner/customer_orders.ipynb
```

The notebook explains every part in plain language, for someone who knows Python only up to
`if` / `elif` / `else`. It is broken into 22 short sections, each pairing a text
explanation with a runnable, commented code cell.

It includes:

- Lists
- Tuples
- Dictionaries
- Sets
- Loops
- Conditional statements
- List and dictionary comprehensions
- Sorting and lambda expressions
- File handling
- Assertions
- Text report generation

It calculates:

- Customer spending
- Customer classifications
- Revenue by category
- Unique products
- Product purchase frequency
- Top customers
- Cross-category purchasing behavior
- Business insights

To run it, activate the Conda environment, open
`version_1_beginner/customer_orders.ipynb` in Visual Studio Code, select the
`customer-orders` kernel, and run the cells in order from top to bottom. See
`version_1_beginner/README.md` for step-by-step instructions.

---

### Version 2 — Advanced AI-Assisted Dashboard

Location:

```text
version_2_advanced_ai/
```

This version was designed and implemented with Codex acting as an AI software-development agent.

It includes:

- Interactive Streamlit dashboard
- CSV and Excel uploads
- Built-in example data
- Data validation and cleaning
- Configurable customer segmentation
- Interactive filters
- KPI cards
- Plotly visualizations
- Customer, product, category, and revenue analysis
- Cross-category purchasing analysis
- Deterministic executive insights
- CSV and Excel exports
- Executive report generation
- Logging
- Modular architecture
- Type hints and docstrings
- Automated tests

The advanced version reproduces the verified results of the beginner version when using the example dataset.

## Verified Example Results

- Customers: 8
- Orders: 19
- Categories: 3
- Unique products: 14
- Total revenue: $667.00
- Top customer: Alice — $150.00
- Highest-revenue category: Electronics — $245.00
- Most frequently purchased product: T-Shirt — 3 purchases

## Environment

The project was developed using:

- Windows
- PowerShell
- Visual Studio Code
- Conda
- Python 3.14

## Run the Advanced Dashboard

Activate the Conda environment:

```powershell
conda activate customer-orders
```

Enter the advanced project folder:

```powershell
cd .\version_2_advanced_ai
```

Start the application:

```powershell
python -m streamlit run app.py
```

Open the following address if the browser does not launch automatically:

```text
http://localhost:8501
```

Stop the application with:

```text
Ctrl + C
```

## Run the Automated Tests

From `version_2_advanced_ai`:

```powershell
python -m pytest -q
```

## Project Development Approach

This project demonstrates two complementary learning approaches:

1. Building software manually to understand Python fundamentals and program logic.
2. Using an AI coding agent to design, implement, test, and document a more advanced application.

The AI-generated implementation was not accepted automatically. It was independently tested, reviewed, and compared against known results from the beginner version.

## Git Versions

The repository includes the following Git tags:

```text
v1.0-beginner
v2.0-advanced-ai
```

These tags mark the completed beginner and advanced versions.

## Future Enhancements

Possible future improvements include:

- PDF report generation
- Deployment to a cloud platform
- Database integration
- Authentication and multiple users
- Time-series analysis using order dates
- Regional sales analysis
- A secure optional LLM provider for narrative insights
- Persistent business data storage

## Important Note

The core analytics are deterministic and do not require an API key or external AI service.

All business metrics are calculated directly from validated data.
