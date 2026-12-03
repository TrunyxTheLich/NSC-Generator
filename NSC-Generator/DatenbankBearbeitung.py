from DatenbankBefehle import NSCDatenbank


def namen_anzeigen(datenbank):
    for nummer, vorname, nachname in datenbank.namen_mit_nummer_abrufen():
        print(f"{nummer}: {vorname} {nachname}")


def rassen_anzeigen(datenbank):
    for nummer, rasse in datenbank.rassen_mit_nummer_abrufen():
        print(f"{nummer}: {rasse}")


def name_bearbeiten(datenbank, vorhandenen_aendern):
    if vorhandenen_aendern:
        namen_anzeigen(datenbank)
        nummer = input("Nummer des Namens: ").strip()
        if not nummer.isdecimal():
            print("Gib eine gültige Nummer ein.")
            return

    vorname = input("Vorname: ").strip()
    nachname = input("Nachname: ").strip()
    if not vorname or not nachname:
        print("Gib einen Vor- und Nachnamen ein.")
        return

    if vorhandenen_aendern:
        if not datenbank.name_aendern(nummer, vorname, nachname):
            print("Diese Nummer gibt es nicht.")
            return
    else:
        datenbank.name_hinzufuegen(vorname, nachname)

    print("Name gespeichert.")


def rasse_bearbeiten(datenbank, vorhandene_aendern):
    if vorhandene_aendern:
        rassen_anzeigen(datenbank)
        nummer = input("Nummer der Rasse: ").strip()
        if not nummer.isdecimal():
            print("Gib eine gültige Nummer ein.")
            return

    rasse = input("Rasse: ").strip()
    if not rasse:
        print("Gib eine Rasse ein.")
        return

    if vorhandene_aendern:
        if not datenbank.rasse_aendern(nummer, rasse):
            print("Diese Nummer gibt es nicht.")
            return
    else:
        datenbank.rasse_hinzufuegen(rasse)

    print("Rasse gespeichert.")


def loeschnummer_abfragen(eintraege, eingabefrage):
    if not eintraege:
        print("Es gibt keine Einträge zum Löschen.")
        return None

    for nummer, beschreibung in eintraege.items():
        print(f"{nummer}: {beschreibung}")

    auswahl = input(eingabefrage).strip()
    if auswahl not in eintraege:
        print("Diese Nummer gibt es nicht.")
        return None

    beschreibung = eintraege[auswahl]
    bestaetigung = input(f"„{beschreibung}“ wirklich löschen? (ja/nein): ")
    if bestaetigung.strip().lower() != "ja":
        print("Löschen abgebrochen.")
        return None

    return int(auswahl)


def name_loeschen(datenbank):
    namen = {}
    for nummer, vorname, nachname in datenbank.namen_mit_nummer_abrufen():
        namen[str(nummer)] = f"{vorname} {nachname}"

    nummer = loeschnummer_abfragen(namen, "Nummer des Namens: ")
    if nummer is None:
        return

    if datenbank.name_loeschen(nummer):
        print("Eintrag gelöscht.")
    else:
        print("Der Eintrag wurde nicht gefunden.")


def rasse_loeschen(datenbank):
    rassen = {}
    for nummer, rasse in datenbank.rassen_mit_nummer_abrufen():
        rassen[str(nummer)] = rasse

    nummer = loeschnummer_abfragen(rassen, "Nummer der Rasse: ")
    if nummer is None:
        return

    if datenbank.rasse_loeschen(nummer):
        print("Eintrag gelöscht.")
    else:
        print("Der Eintrag wurde nicht gefunden.")


datenbank = NSCDatenbank()
datenbank.datenbank_einrichten()

while True:
    auswahl = input("""
1  Namen anzeigen
2  Namen hinzufügen
3  Namen löschen
4  Namen ändern
5  Rassen anzeigen
6  Rasse hinzufügen
7  Rasse löschen
8  Rasse ändern
0  Beenden
Auswahl: """).strip()

    match auswahl:
        case "1":
            namen_anzeigen(datenbank)
        case "2":
            name_bearbeiten(datenbank, vorhandenen_aendern=False)
        case "3":
            name_loeschen(datenbank)
        case "4":
            name_bearbeiten(datenbank, vorhandenen_aendern=True)
        case "5":
            rassen_anzeigen(datenbank)
        case "6":
            rasse_bearbeiten(datenbank, vorhandene_aendern=False)
        case "7":
            rasse_loeschen(datenbank)
        case "8":
            rasse_bearbeiten(datenbank, vorhandene_aendern=True)
        case "0":
            break
        case _:
            print("Wähle eine Nummer aus dem Menü.")
