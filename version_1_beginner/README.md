# Customer Order Analyzer — Beginner Version

## Project description

This is a Python program, presented as a **step-by-step teaching notebook**, that analyzes
customer orders for an e-commerce business.

It stores customer and order information, calculates spending and revenue,
classifies customers, compares product categories, identifies top customers,
and generates a text report with business insights.

The whole program lives in one file:

```text
customer_orders.ipynb
```

## Who this is for

This notebook is written for someone who knows Python only up to `if` / `elif` / `else`.
Every new idea (lists, tuples, dictionaries, sets, loops, comprehensions, and so on) is
explained in plain language the first time it appears.

The program is broken into **22 short sections**. Each section has:

- a **text cell** explaining *what* the code does and *why*, in beginner-friendly words, and
- a **code cell** with helpful inline comments you can run and change.

## Python concepts used

- Variables
- Strings, integers, and floats
- Lists
- Tuples
- Dictionaries
- Sets
- `for` loops
- `if`, `elif`, and `else`
- List comprehensions
- Dictionary comprehensions
- Tuple unpacking
- Sorting with `sorted()`
- Lambda expressions
- File handling
- Assertions

## Main analyses

The program calculates:

- Total spending by customer
- Customer classifications
- Revenue by category
- Unique products
- Customers by category
- Top three highest-spending customers
- Customers purchasing from multiple categories
- Product purchase frequency
- Key business insights

## Customer classification rules

- High-value buyer: more than $100
- Moderate buyer: from $50 through $100
- Low-value buyer: less than $50

## Requirements

- Python 3.14 or later
- No external libraries are required by the program itself
- `jupyter` and `ipykernel` must be available in the Conda environment so the notebook can
  run (VS Code will offer to install them if they are missing)

## How to open and run the notebook

1. Open the project folder in Visual Studio Code.
2. Activate the Conda environment:

   ```powershell
   conda activate customer-orders
   ```

3. Open `customer_orders.ipynb`.
4. When VS Code asks for a **kernel**, choose the `customer-orders` Conda environment.
5. Run the cells **in order, from top to bottom**, using **`Shift` + `Enter`** on each one
   (or the **Run All** button).

> ⚠️ Run the cells in order. Each cell builds on the ones before it, so skipping around can
> cause a `NameError`.

## What it produces

As you run the cells, each section prints its results directly below it. The final sections
build a full text report and save it to:

```text
version_1_beginner/output/customer_report.txt
```

## Expected results

When you run every cell, the last section prints **"All validation checks passed
successfully"** and the analysis produces these verified figures:

- Customers: 8
- Orders: 19
- Categories: 3
- Unique products: 14
- Total revenue: $667.00
- Top customer: Alice — $150.00
- Highest-revenue category: Electronics — $245.00
- Most frequently purchased product: T-Shirt — 3 purchases
