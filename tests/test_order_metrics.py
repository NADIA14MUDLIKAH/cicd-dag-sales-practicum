"""Unit test fungsi rata-rata nilai transaksi."""

import unittest
from pathlib import Path

from src.order_metrics import average_order_value
from src.sales_transform import load_sales

ROOT = Path(__file__).resolve().parents[1]


class TestOrderMetrics(unittest.TestCase):
    def test_average_order_value_from_dataset(self):
        rows = load_sales(ROOT / "data" / "sales.csv")
        self.assertAlmostEqual(average_order_value(rows), 43875.0)

    def test_average_order_value_rejects_empty_rows(self):
        with self.assertRaises(ValueError):
            average_order_value([])


if __name__ == "__main__":
    unittest.main()
