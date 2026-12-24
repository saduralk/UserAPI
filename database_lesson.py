import sqlite3

# Connect to a database file.
connection = sqlite3.connect('lesson7.db')

# Create a cursor to execute SQL commands.
cursor = connection.cursor()

# Create a users table.
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    role TEXT NOT NULL)'''
               )

# Insert a user using Python variables.
new_name = "Ethan"
new_age = 28
new_role = "User"

cursor.execute(
    "INSERT INTO users (name, age, role) \
    VALUES (?, ?, ?)",
    (new_name, new_age, new_role)
)

print("New user inserted successfully!")

# Save the changes.
connection.commit()

new_user_id = cursor.lastrowid

cursor.execute(
    "SELECT * FROM users WHERE id = ?",
    (new_user_id,)
)
new_user = cursor.fetchone()
print("New user ID:", new_user_id)

# Close the connection.
connection.close()