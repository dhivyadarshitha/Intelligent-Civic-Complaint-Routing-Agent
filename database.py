import sqlite3

def create_table():
    conn = sqlite3.connect("complaints.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            citizen_name TEXT,
            location TEXT,
            complaint TEXT,
            category TEXT,
            department TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_complaint(name, location, complaint, category, department):
    conn = sqlite3.connect("complaints.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (citizen_name, location, complaint, category, department)
        VALUES (?, ?, ?, ?, ?)
    """, (name, location, complaint, category, department))

    conn.commit()
    ticket_id = cursor.lastrowid
    conn.close()

    return ticket_id
def get_complaints():
    conn = sqlite3.connect("complaints.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints ORDER BY ticket_id DESC")
    data = cursor.fetchall()

    conn.close()

    return data
def get_complaint_stats():
    conn = sqlite3.connect("complaints.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM complaints")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT category, COUNT(*)
        FROM complaints
        GROUP BY category
    """)
    category_stats = cursor.fetchall()

    conn.close()

    return total, category_stats
