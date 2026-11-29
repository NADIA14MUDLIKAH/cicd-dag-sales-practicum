"""Metrik tambahan untuk Tugas C."""

from src.sales_transform import total_revenue


def average_order_value(rows):
    """Menghitung rata-rata nilai transaksi."""
    if not rows:
        raise ValueError("Data transaksi kosong")
    return total_revenue(rows) / len(rows)
