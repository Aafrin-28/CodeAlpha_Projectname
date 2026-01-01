import sqlite3
import hashlib
from datetime import datetime
def initialize_database():
    conn = sqlite3.connect("data_store.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS data_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            data_hash TEXT UNIQUE,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()
def validate_data(data):
    if not data:
        return False
    if len(data.strip()) < 3:
        return False
    return True
def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()
def is_duplicate(data_hash):
    conn = sqlite3.connect("data_store.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM data_entries WHERE data_hash = ?",
        (data_hash,)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None
def classify_data(is_valid, duplicate):
    if not is_valid:
        return "FALSE_POSITIVE"
    if duplicate:
        return "REDUNDANT"
    return "UNIQUE"
def store_data(content):
    valid = validate_data(content)
    data_hash = generate_hash(content)
    duplicate = is_duplicate(data_hash)

    classification = classify_data(valid, duplicate)

    if classification == "UNIQUE":
        conn = sqlite3.connect("data_store.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO data_entries (content, data_hash, created_at)
            VALUES (?, ?, ?)
        """, (content, data_hash, datetime.now().isoformat()))

        conn.commit()
        conn.close()
        return "Data stored successfully"

    return f"Rejected: {classification}"
def main():
    initialize_database()

    while True:
        print("\n--- Data Redundancy Removal System ---")
        data = input("Enter data (or type 'exit' to quit): ")

        if data.lower() == "exit":
            print("Exiting system...")
            break

        result = store_data(data)
        print(result)

if __name__ == "__main__":
    main()
