# Shop Sales & UPI Payment Analysis

**By Ravivarma Pesingi** — B.Tech Data Science (expected 2027), GIET Rajamahendravaram

## Problem
Small shops depend on UPI QR payments. When a QR fails to scan
(damaged poster, poor internet, camera trouble), the payment stops
and the shop can lose the sale. This project measures that problem
with data.

## What I did
- Built a sample dataset of 1,200 shop transactions over 45 days
  (kirana, tiffin hotel, tea stall, medical and mobile shops).
  Sample data is used for learning and is labelled as such.
- Cleaned the data with pandas (duplicates, types, invalid amounts).
- Analysed sales by payment method, category and hour of day.
- Measured QR scan failures and the sales value at risk.
- Made charts with Matplotlib.

## Key findings
- UPI QR = 62.7% of transactions
- 9.3% of UPI payments had a QR scan failure
- Rs 40,380 of sales at risk in 45 days from failed scans
- Peak sales hour: 1 PM

Full report: `output/findings.md`

## Idea connection
This analysis supports my QR parallel-code idea: every payment QR
also carries a short code (like `Tf5hz`) that a customer can type
or speak on a call when scanning fails.

## How to run
```bash
pip install pandas numpy matplotlib
python analysis.py
```

## Tools
Python · pandas · NumPy · Matplotlib · Excel
