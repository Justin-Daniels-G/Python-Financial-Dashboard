"""Build a browser dashboard from a fictional monthly ledger."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent
CATEGORIES = ['Income', 'Housing', 'Food', 'Transit', 'Other']


def summarize(rows):
    if rows.empty or rows.isna().any().any() or not rows.id.is_unique:
        raise ValueError("Check missing records, empty fields and duplicate IDs")
    if not rows.category.isin(CATEGORIES).all():
        raise ValueError("Unmapped category")
    if not pd.api.types.is_integer_dtype(rows.amount_cents):
        raise ValueError("Expected whole cents")
    dates = pd.to_datetime(rows.date, format='%Y-%m-%d', errors='raise')
    if dates.isna().any():
        raise ValueError("Missing date")
    monthly = rows.groupby([dates.dt.strftime('%Y-%m').rename('month'), 'category'])
    amounts = monthly.amount_cents.sum().unstack(fill_value=0)
    amounts = amounts.reindex(columns=CATEGORIES, fill_value=0)
    amounts['Balance'] = amounts.sum(axis=1)
    if amounts.Balance.sum() != rows.amount_cents.sum():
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
