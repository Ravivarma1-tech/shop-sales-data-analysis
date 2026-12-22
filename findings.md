# Shop Sales & UPI Payment Analysis — Findings

Sample data: 1200 transactions over 45 days (learning dataset).

## Key numbers
- Total sales: Rs 734,562
- Average bill: Rs 612
- UPI QR share: 62.7% of transactions
- QR scan failures: 70 of 752 UPI payments (9.3%)
- Sales at risk from failed QR scans: Rs 40,380
- Peak sales hour: 13:00
- Top category: Medicine (Rs 139,099)

## What this means
1. UPI QR is the main payment method, so a failed scan directly
   blocks sales. Even a 9% failure rate puts
   Rs 40,380 of sales at risk in 45 days for these shops.
2. A short parallel code beside the QR (type the code instead of
   scanning) is one backup for exactly these failed payments.
3. Shops earn most around 13:00, so queues and scan
   retries hurt most at that hour.

## Tools used
Python, pandas, NumPy, Matplotlib. Data cleaning, grouping,
aggregation and visualisation.
