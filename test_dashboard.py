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

    def test_missing_categories(self):
        self.assertEqual(summarize(self.rows.iloc[:1]).Spending.iloc[0], 0)
