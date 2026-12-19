# Suspicious Transaction Triage with Python and Pandas

A small fraud-analytics project that automates the first step of an investigation: instead of reviewing every transaction by hand, a Python script flags the ones that show multiple signs of suspicious behavior and exports them to an Excel report for review.

> Note: the dataset is fictional and was created for study purposes. It contains 40 customers and 304 transactions.

## How it works

The script (`detectar_suspeitas.py`) loads two CSV files — customers and transactions — joins them on `cliente_id` (the Pandas equivalent of a SQL JOIN), extracts the hour from each transaction timestamp, and applies four alert rules:

| Rule | Logic |
|---|---|
| Transaction outside the customer's city | `cidade_transacao != cidade_cliente` |
| Transaction in the early morning hours | hour between 0 and 5 |
| Denied transaction | `status == "Negada"` |
| High-value transaction | `valor > 1500` (more than 3x the average ticket of R$ 468.51) |

Each transaction receives a score equal to the number of rules it triggers. Transactions with **2 or more signals** are exported to `relatorio_suspeitas.xlsx`, sorted by customer and date.

The idea behind the score is simple: a single signal can have a legitimate explanation (traveling, a large purchase), but multiple signals at the same time deserve investigation.

## Results

Out of 304 transactions, the script flagged **25 as suspicious**:

- **Customer 007 — 14 flagged transactions:** high-value online purchases made in the early morning hours from a different city, followed by denials.
- **Customer 023 — 10 flagged transactions:** a sequence of denied transactions in another city within a short time window.
- **Customer 013 — 1 flagged transaction:** a possible false positive, which is expected in triage — the script generates cases for investigation, not conclusions.

For context: 38 of the 304 transactions (12.5%) were denied, 53 happened outside the customer's city, and 14 happened between midnight and 5 a.m.

## Tools

- Python with Pandas for data loading, joining, rules and scoring
- Excel report generated automatically with `to_excel`
- The same dataset was also analyzed in a Power BI dashboard (KPIs, denied rate, transactions by customer and channel)

## How to run

```bash
pip install pandas openpyxl
python detectar_suspeitas.py
```

This generates `relatorio_suspeitas.xlsx` with the flagged transactions.
