import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "meeting.db")

conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()

def init_db():
    
    # Create tables if they don't already exist
    # cursor.execute('''CREATE TABLE IF NOT EXISTS
    cursor.execute(
        """
            CREATE TABLE IF NOT EXISTS
            meetings (
                meeting_title TEXT UNIQUE,
                meeting_id TEXT UNIQUE,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """
    )
    
    # meeting_title - title
    # meeting_id - uuid4
    conn.commit()


def insert_meeting(meeting_title: str, meeting_id: str):
    # Insert component if it does not already exist

    cursor.execute("INSERT OR IGNORE INTO meetings (meeting_title, meeting_id) VALUES (?, ?)", (meeting_title, meeting_id))
    conn.commit()

    print(f"{meeting_title} inserted in DB as unique id - {meeting_id}")


def get_meeting_id(meeting_titles: list = None):
# async def get_meeting_id(meeting_title: str = None):
    
    if meeting_titles:
        placeholders = ', '.join(['?'] * len(meeting_titles))
        
        query = f"SELECT meeting_id FROM meetings WHERE meeting_title IN ({placeholders}) ORDER BY created_at DESC"
        cursor.execute(query, meeting_titles)
        
    else: 
        query = "SELECT meeting_id FROM meetings ORDER BY created_at DESC"
        cursor.execute(query)
        
    # Retrieve all component names ordered by creation time
    rows = cursor.fetchall()

    # temp = [row[0] for row in rows]
    # print(temp)

    return [row[0] for row in rows]


def delete_meeting(meeting_title):
    # Delete a component by name
    cursor.execute('DELETE FROM meetings WHERE meeting_title = ?', (meeting_title,))
    conn.commit()


# Initialize the database and tables
init_db()
