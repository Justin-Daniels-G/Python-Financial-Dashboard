"""Build a browser dashboard from a fictional monthly ledger."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent
CATEGORIES = ['Income', 'Housing', 'Food', 'Transit', 'Other']


def summarize(rows):
    required = {'id', 'category', 'date', 'amount_cents'}
    if not required.issubset(rows) or not rows.columns.is_unique:
        raise ValueError("Expected a ledger with unique column names and all required fields")
    if rows.empty or rows.isna().any().any() or not rows.id.is_unique:
        raise ValueError("Check missing records, empty fields and duplicate IDs")
    ids = rows.id.astype(str).str.strip()
    if ids.eq('').any():
        raise ValueError("Missing transaction ID")
    if not ids.is_unique:
        raise ValueError("Duplicate transaction IDs after trimming whitespace")
    if not rows.category.isin(CATEGORIES).all():
        raise ValueError("Unmapped category")
    if not pd.api.types.is_integer_dtype(rows.amount_cents):
        raise ValueError("Expected whole cents")
    dates = pd.to_datetime(rows.date, format='%Y-%m-%d', errors='raise')
    if dates.isna().any():
        raise ValueError("Missing date")
    if (rows.loc[rows.category.eq('Income'), 'amount_cents'] <= 0).any():
        raise ValueError("Income must be positive")
    periods = dates.dt.to_period('M')
    if periods.nunique() != len(pd.period_range(periods.min(), periods.max(), freq='M')):
        raise ValueError("Missing month in the ledger")
    monthly = rows.groupby([dates.dt.strftime('%Y-%m').rename('month'), 'category'])
    amounts = monthly.amount_cents.sum().unstack(fill_value=0)
    amounts = amounts.reindex(columns=CATEGORIES, fill_value=0)
    amounts['Balance'] = amounts.sum(axis=1)
    source_totals = rows.amount_cents.groupby(dates.dt.strftime('%Y-%m')).sum()
    if not amounts.Balance.equals(source_totals):
        raise ValueError("Ledger did not reconcile")
    amounts['Spending'] = amounts.Income - amounts.Balance
    return amounts


def build():
    table = summarize(pd.read_csv(ROOT / 'transactions.csv'))
    template = (ROOT / 'template.html').read_text(encoding='utf8')
    site = template.replace('/*DATA*/null', json.dumps(table.to_dict(orient='index')))
    (ROOT / 'index.html').write_text(site, encoding='utf8')


if __name__ == '__main__':
    build()
