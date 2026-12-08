import sqlite3


def _get_counts_from_db(tickets):
    conn = sqlite3.connect(":memory:")
    try:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE tickets (
                id TEXT,
                category TEXT
            )
            """
        )
        rows = [(t["id"], t["category"]) for t in tickets]
        cur.executemany(
            "INSERT INTO tickets (id, category) VALUES (?, ?)",
            rows,
        )
        cur.execute(
            """
            SELECT category, COUNT(*) AS cnt
            FROM tickets
            GROUP BY category
            ORDER BY cnt DESC, category ASC
            """
        )
        return cur.fetchall()
    finally:
        conn.close()


def category_counts(tickets):
    return _get_counts_from_db(tickets)


def top_category(tickets):
    if not tickets:
        return None
    counts = _get_counts_from_db(tickets)
    return counts[0][0]
