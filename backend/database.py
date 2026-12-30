import sqlite3

DB_FILE = "incidents.db"


def run(query, values=()):
    connection = sqlite3.connect(DB_FILE)
    connection.row_factory = sqlite3.Row
    cursor = connection.execute(query, values)
    rows = [dict(row) for row in cursor.fetchall()]
    connection.commit()
    connection.close()
    return rows


def create_table():
    run("""CREATE TABLE IF NOT EXISTS incidents (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               created TEXT DEFAULT (datetime('now', 'localtime')),
               report TEXT,
               location TEXT,
               type TEXT,
               priority TEXT)""")


def add_incident(report, location, kind, priority):
    run("INSERT INTO incidents (report, location, type, priority) VALUES (?, ?, ?, ?)",
        (report, location, kind, priority))


def get_incidents():
    return run("""SELECT * FROM incidents ORDER BY
                  CASE priority WHEN 'Critical' THEN 1 WHEN 'High' THEN 2 WHEN 'Medium' THEN 3 ELSE 4 END, id""")


def get_incident(incident_id):
    rows = run("SELECT * FROM incidents WHERE id = ?", (incident_id,))
    return rows[0] if rows else None


def resolve_incident(incident_id):
    run("DELETE FROM incidents WHERE id = ?", (incident_id,))
