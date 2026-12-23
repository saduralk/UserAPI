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

# Insert users into the database.
#cursor.execute("INSERT INTO users (name, age, role) " \
#"VALUES ('Alice', 25, 'admin')")

#cursor.execute("INSERT INTO users (name, age, role) " \
#"VALUES ('Bob', 31, 'user')")

#cursor.execute("INSERT INTO users (name, age, role) " \
#"VALUES ('Charlie', 19, 'user')")

#cursor.execute("INSERT INTO users (name, age, role) " \
#"VALUES ('Diana', 42, 'moderator')")

# Update Alice's role.
cursor.execute("""
UPDATE users
SET role = 'moderator'
WHERE id = 1
""")

# Retrieve all users from the database.
# cursor.execute("SELECT * FROM users WHERE age < 30 AND role = 'user'")

# Fetch all returned records.
#users = cursor.fetchall()

# Display the records.
#for user in users:
#    print(user)

# Save the changes.
connection.commit()

print("Users updated successfully!")

cursor.execute("SELECT * FROM users WHERE id = 1")
print(cursor.fetchall())

# Close the connection.
connection.close()