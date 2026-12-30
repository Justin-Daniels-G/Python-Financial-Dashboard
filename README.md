# Why did the monthly balance fall when income rose?

March income rose by **$100**, but the monthly balance fell by **$180**. Spending rose by $280. The largest change was $260 in the Other category, after accounting for a $50 refund.

[Download the interactive dashboard](https://github.com/Justin-Daniels-G/Python-Financial-Dashboard/raw/refs/heads/main/index.html) and open it locally in a browser. Choose February and March, then select **Other** in the comparison table to trace the change. [Read the notebook](Interactive-Dashboard.ipynb) for the Python analysis.

This is a refresh of my earlier Python dashboard tutorial. The example uses 19 fictional transactions. No banking data, API credentials or server are required.

## Reproduce the analysis

From the extracted [project](https://github.com/Justin-Daniels-G/Python-Financial-Dashboard/archive/refs/heads/main.zip), use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest
python dashboard.py
```

Open index.html. The optional notebook runs from the same folder in a Jupyter environment with pandas installed. The Python script aggregates signed integer cents by calendar month and reconciles the result to the source ledger before writing the dashboard. The browser only receives monthly aggregates.

## Assumptions

Income and refunds are positive. Purchases are negative. Refunds carry their original spending category. The example covers three consecutive months, uses one currency and assumes a single income category. Balance means net cash flow for that month. It excludes the opening account balance.

The tests cover duplicate IDs, invalid dates and categories, fractional cents, missing values, missing categories, input order, the refund and expected monthly totals. The sample is too small to support a forecast.
