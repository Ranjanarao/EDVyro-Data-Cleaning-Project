Orders Data Cleaning Project

What it does

This project cleans a messy online orders CSV export using Python and Pandas. It standardizes dates, city names, prices and order statuses, removes exact duplicate rows, handles missing quantities without guessing, and calculates revenue by city for delivered orders.

Features

- Supports three different date formats.
- Standardizes city names and capitalization.
- Cleans prices containing ₹ symbols and commas.
- Handles missing quantities safely.
- Normalizes order statuses.
- Removes exact duplicate rows.
- Calculates revenue for each order.
- Generates a cleaning report and revenue summary by city.

Requirements

- Python 3.10 or newer
- Pandas
- Pytest (for running tests)

Install

Create and activate a virtual environment:

python -m venv .venv

Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run

Execute the cleaning script:

python clean_orders.py data/messy-orders-sample.csv orders_clean.csv

The cleaned data will be saved as "orders_clean.csv".

Sample Output

Cleaning report
  rows_before: 126
  date_format_variants: 58
  city_spelling_variants: 35
  price_format_variants: 27
  blank_quantities: 10
  status_spelling_variants: 51
  duplicates_removed: 6
  rows_after: 120

Delivered orders with missing quantity: 4

Revenue by city (Delivered orders only):
Pune       23609.0
Jaipur     18804.0
Lucknow    18788.0
Mumbai     18273.0
Indore     15926.0
Nagpur     12019.0

Tests

Run the automated tests using:

pytest -q

All 5 tests passed:

- Date parsing
- City cleaning
- Price cleaning
- Quantity cleaning
- Status normalization

Notes and Decisions

- Missing quantities are kept as missing values. They are not filled with guessed numbers.
- Dates in DD/MM/YYYY format are interpreted as day-first.
- Exact duplicate rows are removed.
- Revenue is calculated as quantity multiplied by unit price.
- Orders with missing quantities are excluded from revenue calculations.
- Revenue by city includes Delivered orders only.

Future Improvements

- Add more validation tests for the complete cleaning process.
- Generate a separate detailed cleaning report automatically.
- Add visual charts for city-wise revenue analysis.

Tools and Technologies

Python, Pandas, Pytest, CSV