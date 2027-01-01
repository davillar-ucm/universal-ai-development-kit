from datetime import datetime, timezone


def parse_time(text):
    """Turn the ISO 8601 text of a request into a datetime without offset."""
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is not None:
        moment = moment.astimezone(timezone.utc).replace(tzinfo=None)
    return moment


def to_text(moment):
    return moment.isoformat(timespec="minutes")
