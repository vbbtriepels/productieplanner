import sqlite3

conn = sqlite3.connect("gebruikers.db")
cursor = conn.cursor()

tabelnaam = "'Productie Planner'"

def main():
    conn.close()

if __name__ == "__main__":
    main()