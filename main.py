import sqlite3
import sys

conn = sqlite3.connect("planner.db")
cursor = conn.cursor()

# basis variabelen
tabelnaam = "'Productie Orders'"
kolommen = ["Auto Model", "Aantal", "Productie Datum", "Status"]
hoofdMenuOpties = ["help", "invoeren", "weergeven", "ophalen", "verwijder", "exit"] # TODO wijzig functie

def hoofdmenu(): # het hoofdmenu, dit blijf in de main() herhalen tot er exit is gegeven
    optie = input("\nWat wilt u doen: ").strip().lower()
    if optie == "help":
        help()
    elif optie == "invoeren":
        dataInvoeren()
    elif optie == "weergeven":
        afspraakWeergeven()
    elif optie == "ophalen":
        idOphalen()
    elif optie == "verwijder":
        dataVerwijderen()
    elif optie == "exit":
            sys.exit()
    else:
        print("Optie niet herkend.")

def maakTabel(): # wordt 1 keer uitgevoerd aan het begin van het script, daarna niet meer
    cursor.execute(f"""CREATE TABLE IF NOT EXISTS {tabelnaam} (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        Auto_Model TEXT NOT NULL,
                        Aantal TEXT NOT NULL,
                        Productie_Datum TEXT NOT NULL,
                        Status TEXT NOT NULL)""") # Maakt een SQLite tabel aan met verschillende kolommen
    conn.commit() # past alles hierboven toe aan het bestand "planner.db"

def help(): # print alle opties
    print("Opties: ")
    for optie in hoofdMenuOpties:
        print(" -" + optie.capitalize())

def dataInvoeren(): # deze functie is verantwoordelijk voor het invoeren van data in de tabel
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
    for kolom in kolommen: # een for loop die bij elke item blijft gaan totdat de waarde niet leeg is
        while True:
            waarde = input(f"Waarde voor {kolom}: ").strip()
            if waarde == "":
                print("Waarde kan niet leeg zijn.")
            else:
                waardes.append(waarde)
                break
    kolomnamen = ", ".join(kolommenInvoeren) # maakt een str met alle kolomnamen waar waardes ingevoerd in moeten worden gescheiden met een comma
    plaatsvervanger = ", ".join(["?"] * len(kolommenInvoeren)) # maakt een str met vraagtekens gescheiden met comma's, evenveel als als dat er kolommen zijn
    cursor.execute(f"INSERT INTO {tabelnaam} ({kolomnamen}) VALUES ({plaatsvervanger})", waardes)
    conn.commit()

def afspraakWeergeven(): # DONE
    while True:
        PId = input("Van welke afspraak (id) wilt u informatie zien: ").strip().lower()
        if PId == "":
            print("Waarde kan niet leeg zijn.")
        else:
            resultaten = []
            for id in PId:
                cursor.execute(f"SELECT * FROM {tabelnaam} WHERE id='{id}'")
                resultaten.append(cursor.fetchall())
            if resultaten:
                print("Id | " + " | ".join(kolommen))
                for rij in resultaten:
                    for item in rij:
                        print(" | ".join(str(waarde) for waarde in item))
            else:
                print("Geen afspraak gevonden met dit id.")
            break

def idOphalen(): # deze functie is er als de gebruiker het id van een item wilt vinden dmv een modelnaam of een datum
    # datum / model
    datumOfNaam = input("Wilt u gebruik maken van een productiedatum of een modelaam: ").strip().lower()
    if datumOfNaam in ("productiedatum", "datum", "productie"):
        while True:
            datum = input("Van welke productiedatum wilt u het id zien: ").strip().lower()
            if datum == "":
                print("Waarde kan niet leeg zijn.")
            else:
                cursor.execute(f"SELECT * FROM {tabelnaam} WHERE Productie_Datum='{datum}'")
                resultaat = cursor.fetchall()
                break
        try:
            print("Het id: " + str(resultaat[0][0]))
        except IndexError:
            print("De productiedatum bestaat niet")
    elif datumOfNaam in ("modelnaam", "model", "naam"):
        while True:
            modelnaam = input("Van welke modelnaam wilt u het id zien: ").lower().strip()
            if modelnaam == "":
                print("Waarde kan niet leeg zijn.")
            else:
                cursor.execute(F"SELECT * FROM {tabelnaam} WHERE Auto_Model='{modelnaam}'")
                resultaat = cursor.fetchall()
                break
        try:
            print("Het id: " + str(resultaat[0][0]))
        except IndexError:
            print("Het model bestaat niet")

def dataVerwijderen(): # deze functie is verantwoordelijk om data te verwijderen uit een tabel | DONE
    PId = input("Wat zijn de id's: ").strip()
    veiligheidsmaatregel = input("Weet u het zeker (ja/nee): ").lower().strip()
    if veiligheidsmaatregel in ("ja", "j", "y", "yes"):
        for id in PId:
            cursor.execute(f"DELETE FROM {tabelnaam} WHERE id='{id}'")
        conn.commit()
    else:
        print("Data niet verwijderd.")

def main(): # main loop
    maakTabel()
    print("Welkom bij de productieplanner!")
    running = True
    while running:
        hoofdmenu()

    conn.close()

if __name__ == "__main__":
    main()