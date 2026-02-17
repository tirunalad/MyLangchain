import sqlite3
import os

# Define the database directory and file path
db_dir = "SalesDB"
db_path = os.path.join(db_dir, "sales.db")

# Create the directory if it doesn't exist
if not os.path.exists(db_dir):
    os.makedirs(db_dir)
    print(f"Created directory: {db_dir}")

# Connect to the database (this will create the file if it doesn't exist)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print(f"Connected to database: {db_path}")

# Create a sample table 'users'
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT
    )
''')

# Create a sample table 'sales'
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        product_name TEXT,
        amount REAL,
        date TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')

print("Created tables: 'users', 'sales'")

# Insert some dummy data if empty
cursor.execute("SELECT count(*) FROM users")
if cursor.fetchone()[0] == 0:
    users = [('Alice', 30, 'alice@example.com'), ('Bob', 25, 'bob@example.com'), ('Charlie', 35, 'charlie@example.com')]
    cursor.executemany("INSERT INTO users (name, age, email) VALUES (?, ?, ?)", users)
    
    sales = [
        (1, 'Laptop', 1200.50, '2023-01-15'),
        (1, 'Mouse', 25.00, '2023-01-16'),
        (2, 'Monitor', 300.00, '2023-02-01'),
        (3, 'Headphones', 150.00, '2023-02-10')
    ]
    cursor.executemany("INSERT INTO sales (user_id, product_name, amount, date) VALUES (?, ?, ?, ?)", sales)
    print("Inserted dummy data.")

conn.commit()
conn.close()
print("Database initialization complete.")