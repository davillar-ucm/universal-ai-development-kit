import os

DB_PATH = os.environ.get("BOOKINGS_DB", "bookings.db")
ADMIN_TOKEN = os.environ.get("BOOKINGS_ADMIN_TOKEN")

# The building is one hour ahead of UTC.
BUILDING_UTC_OFFSET_HOURS = 1

ROOMS = {
    "blue": 2500,
    "green": 4000,
}
