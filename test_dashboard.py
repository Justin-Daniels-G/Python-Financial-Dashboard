import unittest
import pandas as pd
from dashboard import ROOT, summarize


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.rows = pd.read_csv(ROOT / 'transactions.csv')

    def test_totals(self):
        t = summarize(self.rows.sample(frac=1, random_state=20))
        self.assertEqual(t.Balance.tolist(), [180000, 183500, 165500])
        self.assertEqual(t.Spending.diff().iloc[-1], 28000)
        self.assertEqual(t.Other.iloc[-1], -45000)

    def test_invalid(self):
        r = self.rows
        for bad in [pd.concat([r, r.iloc[:1]]), r.assign(date='x'),
                    r.assign(category='Unknown'), r.assign(amount_cents=2.5),
                    r.assign(date=None)]:
            with self.subTest(), self.assertRaises(ValueError):
                summarize(bad)

    def test_padded_duplicate_id(self):
        ledger = self.rows.assign(id=self.rows.id.astype(str))
        ledger.loc[1, 'id'] = ' ' + ledger.loc[0, 'id'] + ' '
        with self.assertRaisesRegex(ValueError, 'Duplicate transaction'):
            summarize(ledger)

    def test_missing_categories(self):
        self.assertEqual(summarize(self.rows.iloc[:1]).Spending.iloc[0], 0)

    def test_incomplete_or_invalid_ledger(self):
        r = self.rows
        for bad in (r.drop(columns='amount_cents'), r.assign(id=[' '] + list(r.id[1:])),
                    r[~r.date.str.startswith('2025-02')], r.assign(amount_cents=-1)):
            with self.subTest(), self.assertRaises(ValueError):
                summarize(bad)

    def test_monthly_cash_flow_bridge(self):
        t = summarize(self.rows)
        delta = t.loc['2025-03'] - t.loc['2025-02']
        self.assertEqual(delta[['Income', 'Housing', 'Food', 'Transit', 'Other']].tolist(),
                         [10000, 0, -3000, 1000, -26000])
        self.assertEqual(delta.Balance, delta.Income - delta.Spending)
        self.assertEqual(delta.Balance, -18000)
