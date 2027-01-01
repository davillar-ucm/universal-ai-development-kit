from .amounts import parse_cents, show_cents


class RefundError(Exception):
    pass


def refund(order, text):
    """Take a refund typed by the staff off an order."""
    cents = parse_cents(text)
    if cents <= 0:
        raise RefundError("The refund must be more than zero")
    if cents > order["paid_cents"] - order["refunded_cents"]:
        raise RefundError("The refund is more than what is left")
    order["refunded_cents"] += cents
    return f"Refunded {show_cents(cents)} euros"
