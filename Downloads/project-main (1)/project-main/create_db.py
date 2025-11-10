import sqlite3

# Connect (creates the file if it doesn't exist)
conn = sqlite3.connect("career_counselor.db")
cursor = conn.cursor()

# Create table with the correct structure
cursor.execute("""
CREATE TABLE user_queries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    user_input TEXT,
    ai_response TEXT,
    response_type TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()
print("✅ Database and table 'user_queries' created successfully!")
