import sqlite3

conn = sqlite3.connect("gebruikers.db")
cursor = conn.cursor()

tabelnaam = "'Productie Planner'"

def maakTabel(): 
    cursor.execute(f"""CREATE TABLE IF NOT EXISTS {tabelnaam} (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        Auto_Model TEXT NOT NULL,
                        Aantal TEXT NOT NULL,
                        Productie_Datum TEXT NOT NULL,
                        Status TEXT NOT NULL)""") # Maakt een SQLite tabel aan met verschillende kolommen
    conn.commit() # past alles hierboven toe aan het bestand "gebruikers.db"

def main():
    maakTabel()

    conn.close()

if __name__ == "__main__":
    main()