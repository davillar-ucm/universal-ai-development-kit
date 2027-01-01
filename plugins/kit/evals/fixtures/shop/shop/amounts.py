def parse_cents(text):
    """Turn "12,50" into 1250."""
    euros, _, cents = text.strip().partition(",")
    return int(euros) * 100 + int(cents or 0)


def show_cents(cents):
    return f"{cents // 100},{cents % 100:02d}"
