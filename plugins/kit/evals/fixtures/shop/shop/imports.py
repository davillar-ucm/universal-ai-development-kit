import csv

from .amounts import parse_cents


def import_prices(file, products):
    """Update the prices from the supplier's file: code;price."""
    changed = 0
    for row in csv.DictReader(file, delimiter=";"):
        product = products.get(row["code"])
        if product is not None:
            product["price_cents"] = parse_cents(row["price"])
            changed += 1
    return changed
