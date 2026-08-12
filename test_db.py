from database import Database

db = Database()

connection = db.connect()

if connection:
    print("Connected Successfully!")
else:
    print("Connection Failed")