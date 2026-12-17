import sqlite3
import sys

conn = sqlite3.connect("gebruikers.db")
cursor = conn.cursor()

tabelnaam = "'Productie Planner'"
kolommen = ["Auto Model", "Aantal", "Productie Datum", "Status"]
hoofdMenuOpties = ["help", "invoeren", "verwijder", "ophalen", "exit"]

def hoofdmenu():
    print("Welkom bij de productieplanner!")
    optie = input("Wat wilt u doen: ").strip().lower()
    if optie == "help":
        help()
    elif optie == "exit":
        sys.exit()
    elif optie == "invoeren":
        dataInvoeren()
    elif optie == "ophalen":
        idOphalen()
    elif optie == "verwijder":
        dataVerwijderen()
    else:
        print("Optie niet herkend.")

def maakTabel(): 
    cursor.execute(f"""CREATE TABLE IF NOT EXISTS {tabelnaam} (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        Auto_Model TEXT NOT NULL,
                        Aantal TEXT NOT NULL,
                        Productie_Datum TEXT NOT NULL,
                        Status TEXT NOT NULL)""") # Maakt een SQLite tabel aan met verschillende kolommen
    conn.commit() # past alles hierboven toe aan het bestand "gebruikers.db"

def dataInvoeren():
    cursor.execute(f"PRAGMA table_info({tabelnaam})")
    pragmaData = cursor.fetchall() # alle metadata van de kolommen vanuit de tabel van sqlite3
    if not pragmaData: # als er geen tabel metadata bestaat
        print(f"Tabel {tabelnaam} bestaat niet.")
        return
    kolommenInvoeren = [
        pragmaWaarde[1] for pragmaWaarde in pragmaData # for elke kolom in pragmaData pakt hij de waarde
        if not (pragmaWaarde[5] == 1 and pragmaWaarde[2].upper() == 'INTEGER') # pragmaWaarde[5] is een 1 als de id een primary key is en een 0 als dat niet zo is
    ]
    waardes = []
    for kolom in kolommen:
        waarde = input(f"Waarde voor {kolom}: ").strip()
        waardes.append(waarde)
    kolomnamen = ", ".join(kolommenInvoeren) # maakt een str met alle kolomnamen waar waardes ingevoerd in moeten worden gescheiden met een comma
    plaatsvervanger = ", ".join(["?"] * len(kolommenInvoeren)) # maakt een str met vraagtekens gescheiden met comma's, evenveel als als dat er kolommen zijn
    query = f"INSERT INTO {tabelnaam} ({kolomnamen}) VALUES ({plaatsvervanger})"
    cursor.execute(query, waardes)
    conn.commit()

def dataVerwijderen():
    PId = input("Wat is het id: ").strip() # TODO maak een functie waarbij de gebruiker het ID kan ophalen a.d.h.v. een datum of naam
    veiligheidsmaatregel = input("Weet u het zeker (ja/nee): ").lower().strip()
    if veiligheidsmaatregel in ("ja", "j", "y", "yes"):
        cursor.execute(f"DELETE FROM {tabelnaam} WHERE id='{PId}'")
    else:
        print("Data niet verwijderd.")

def idOphalen():
    # datum / model
    datumOfNaam = input("Wilt u gebruik maken van een productiedatum of een modelaam: ").strip().lower()
    if datumOfNaam == "productiedatum":
        datum = input("Van welke productiedatum wilt u het id zien: ").strip().lower()
        cursor.execute(f"SELECT * FROM {tabelnaam} WHERE Productie_Datum='{datum}'")
        resultaat = cursor.fetchall()
        print("Het id: " + str(resultaat[0][0]))
    elif datumOfNaam == "modelnaam":
        modelnaam = input("Van welke modelnaam wilt u het id zien: ").lower().strip()
        cursor.execute(F"SELECT * FROM {tabelnaam} WHERE Auto-Model='{modelnaam}'")
        resultaat = cursor.fetchall()
        print("Het id: " + str(resultaat[0][0]))

def help():
    print("Opties: ")
    for optie in hoofdMenuOpties:
        print(" -" + optie)

def main():
    maakTabel()
    running = True
    while running:
        hoofdmenu()

    conn.close()

if __name__ == "__main__":
    main()