# Why did the monthly balance fall when income rose?

**[Open live dashboard](https://justin-daniels-g.github.io/Justin-Daniels-G/cash-flow.html)** · [Read the Jupyter notebook](Interactive-Dashboard.ipynb) · [Download offline HTML](https://github.com/Justin-Daniels-G/Python-Financial-Dashboard/raw/refs/heads/main/index.html)

March income rose by **$100**, but the monthly balance fell by **$180**. Spending rose by $280. The largest change was $260 in the Other category, after accounting for a $50 refund.

| Effect on monthly cash flow | February | March | Change |
|---|---:|---:|---:|
| Income | $4,250 | $4,350 | +$100 |
| Housing | −$1,600 | −$1,600 | $0 |
| Food | −$450 | −$480 | −$30 |
| Transit | −$175 | −$165 | +$10 |
| Other | −$190 | −$450 | −$260 |
| **Net cash flow** | **$1,835** | **$1,655** | **−$180** |

The [ledger](transactions.csv) shows one $500 purchase and a $50 refund in March. I would check whether the purchase recurs before treating the drop as a trend.

In the dashboard, compare February and March and select **Other** to trace the change. The [Python script](dashboard.py) builds the same dashboard from the ledger.

This is a refresh of my earlier Python dashboard tutorial. The example uses 19 fictional transactions. No banking data, API credentials or server are required.

## Reproduce the analysis

From the extracted [project](https://github.com/Justin-Daniels-G/Python-Financial-Dashboard/archive/refs/heads/main.zip), use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest
python dashboard.py
```

Open index.html. The optional notebook runs from the same folder in a Jupyter environment with pandas installed. The Python script aggregates signed integer cents by calendar month and reconciles each month to the source ledger before writing the dashboard. The browser only receives monthly aggregates.

## Assumptions

Income and refunds are positive. Purchases are negative. Refunds carry their original spending category. The example covers three consecutive months, uses one currency and assumes a single income category. Balance means net cash flow for that month. It excludes the opening account balance.

The tests cover missing months, nonpositive income, duplicate IDs, invalid dates and categories, fractional cents, missing values, missing categories, input order, the refund and expected monthly totals. The sample is too small to support a forecast.

[More Python, SQL and machine learning projects](https://github.com/Justin-Daniels-G/Justin-Daniels-G#readme)
