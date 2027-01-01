from .amounts import parse_cents


def apply_discount(total_cents, text):
    """Take off a fixed discount typed by the staff, never below zero."""
    return max(0, total_cents - parse_cents(text))
