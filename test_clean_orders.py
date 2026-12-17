import datetime

from clean_orders import clean_city, clean_price, clean_quantity, normalise_status, parse_order_date


def test_dates_in_three_formats():
    assert parse_order_date("2026-08-04") == datetime.date(2026, 8, 4)
    assert parse_order_date("17/08/2026") == datetime.date(2026, 8, 17)
    assert parse_order_date("15 Aug 2026") == datetime.date(2026, 8, 15)
    assert parse_order_date("2 Jul 2026") == datetime.date(2026, 7, 2)
    assert parse_order_date("not a date") is None


def test_city():
    assert clean_city("  LUCKNOW ") == "Lucknow"
    assert clean_city("nagpur") == "Nagpur"


def test_price():
    assert clean_price("\u20b91,899") == 1899
    assert clean_price("349") == 349


def test_quantity():
    assert clean_quantity("") is None
    assert clean_quantity("3") == 3


def test_status():
    assert normalise_status("canceled") == "Cancelled"
    assert normalise_status("Cancelled") == "Cancelled"
    assert normalise_status("DELIVERED") == "Delivered"
    assert normalise_status("shipped") == "Shipped"
