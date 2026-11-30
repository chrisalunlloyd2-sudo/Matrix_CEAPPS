import sys
import json
import sqlite3
import os
from datetime import datetime, timedelta

class MatrixCalendar:
    """
    KAI 9000: Agentic Event & Task Calendar
    """
    def __init__(self, db_path="/data/data/com.termux/files/home/.matrix_ide/database/calendar.db"):
        """Init.

        Args: db_path.
        """
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        # Ensure directory exists
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        conn.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, title TEXT, start_time TEXT, end_time TEXT, type TEXT)")
        conn.close()

    # Reminder hooks
    def set_reminder(self, title, reminder_type="ALARM"):
        # Placeholder for system alarm (e.g., termux-toast or local notification)
        # and email dispatch (e.g., mailx)
        """Set reminder.

        Args: title, reminder_type.
        """
        return {"status": "success", "message": f"Reminder set: {title} via {reminder_type}"}

    def add_event(self, title, start, end, e_type="TASK"):
        """Add event.

        Args: title, start, end, e_type.
        """
        conn = sqlite3.connect(self.db_path)
        conn.execute("INSERT INTO events (title, start_time, end_time, type) VALUES (?, ?, ?, ?)", (title, start, end, e_type))
        conn.commit()
        conn.close()
        return {"status": "success", "event": title}

    def list_today(self):
        """List today (function)."""
        today = datetime.now().strftime("%Y-%m-%d")
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT title, start_time, type FROM events WHERE start_time LIKE ?", (f"{today}%",))
        rows = c.fetchall()
        conn.close()
        return [{"title": r[0], "start": r[1], "type": r[2]} for r in rows]

if __name__ == "__main__":
    cal = MatrixCalendar()
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "today":
            print(json.dumps(cal.list_today()))
        elif cmd == "add" and len(sys.argv) > 4:
            print(json.dumps(cal.add_event(sys.argv[2], sys.argv[3], sys.argv[4])))
    else:
        print("Usage: python3 matrix_calendar.py [today|add title start end]")
