import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    room TEXT NOT NULL,
    start TEXT NOT NULL,      -- building time, without offset
    end TEXT NOT NULL,        -- building time, without offset
    customer TEXT NOT NULL,
    channel TEXT NOT NULL,    -- 'web' or 'partner'
    price_cents INTEGER NOT NULL
)
"""


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.execute(SCHEMA)
        self.db.commit()

    def add(self, booking):
        cursor = self.db.execute(
            "INSERT INTO bookings (room, start, end, customer, channel, price_cents)"
            " VALUES (:room, :start, :end, :customer, :channel, :price_cents)",
            booking,
        )
        self.db.commit()
        return cursor.lastrowid

    def overlapping(self, room, start, end):
        return self.db.execute(
            "SELECT * FROM bookings WHERE room = ? AND start < ? AND end > ?",
            (room, end, start),
        ).fetchall()

    def between(self, start, end):
        return self.db.execute(
            "SELECT * FROM bookings WHERE start >= ? AND start < ? ORDER BY start",
            (start, end),
        ).fetchall()

    def close(self):
        self.db.close()
