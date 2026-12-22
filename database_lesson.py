import sqlite3

# Connect to a database file.
connection = sqlite3.connect('lesson7.db')

# Create a cursor to execute SQL commands.
cursor = connection.cursor()

# Close the connection.
connection.close()