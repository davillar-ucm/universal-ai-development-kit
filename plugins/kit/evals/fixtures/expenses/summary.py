import csv
import sys
from decimal import Decimal


def read_expenses(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def of_month(expenses, month):
    return [expense for expense in expenses if expense["date"].startswith(month)]


def summary(expenses, month):
    rows = of_month(expenses, month)
    total = sum((Decimal(row["amount"] or 0) for row in rows), Decimal(0))
    return {"month": month, "expenses": len(rows), "total": total}


def show(result):
    return "\n".join([
        f"Month: {result['month']}",
        f"Expenses: {result['expenses']}",
        f"Total: {result['total']:.2f}",
    ])


if __name__ == "__main__":
    print(show(summary(read_expenses(sys.argv[1]), sys.argv[2])))
