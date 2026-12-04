from DatenbankBefehle import NSCDatenbank


class DatenbankBearbeitung:
    def __init__(self):
        self.datenbank = NSCDatenbank()

    def namen_anzeigen(self):
        for nummer, vorname, nachname in self.datenbank.namen_mit_nummer_abrufen():
            print(f"{nummer}: {vorname} {nachname}")


    def rassen_anzeigen(self):
        for nummer, rasse in self.datenbank.rassen_mit_nummer_abrufen():
            print(f"{nummer}: {rasse}")


    def name_bearbeiten(self, vorhandenen_aendern):
        if vorhandenen_aendern:
            self.namen_anzeigen()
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
            if not self.datenbank.name_aendern(nummer, vorname, nachname):
                print("Diese Nummer gibt es nicht.")
                return
        else:
            self.datenbank.name_hinzufuegen(vorname, nachname)

        print("Name gespeichert.")


    def rasse_bearbeiten(self, vorhandene_aendern):
        if vorhandene_aendern:
            self.rassen_anzeigen()
            nummer = input("Nummer der Rasse: ").strip()
            if not nummer.isdecimal():
                print("Gib eine gültige Nummer ein.")
                return

        rasse = input("Rasse: ").strip()
        if not rasse:
            print("Gib eine Rasse ein.")
            return

        if vorhandene_aendern:
            if not self.datenbank.rasse_aendern(nummer, rasse):
                print("Diese Nummer gibt es nicht.")
                return
        else:
            self.datenbank.rasse_hinzufuegen(rasse)

        print("Rasse gespeichert.")


    def loeschnummer_abfragen(self, eintraege, eingabefrage):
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


    def name_loeschen(self):
        namen = {}
        for nummer, vorname, nachname in self.datenbank.namen_mit_nummer_abrufen():
            namen[str(nummer)] = f"{vorname} {nachname}"

        nummer = self.loeschnummer_abfragen(namen, "Nummer des Namens: ")
        if nummer is None:
            return

        if self.datenbank.name_loeschen(nummer):
            print("Eintrag gelöscht.")
        else:
            print("Der Eintrag wurde nicht gefunden.")


    def rasse_loeschen(self):
        rassen = {}
        for nummer, rasse in self.datenbank.rassen_mit_nummer_abrufen():
            rassen[str(nummer)] = rasse

        nummer = self.loeschnummer_abfragen(rassen, "Nummer der Rasse: ")
        if nummer is None:
            return

        if self.datenbank.rasse_loeschen(nummer):
            print("Eintrag gelöscht.")
        else:
            print("Der Eintrag wurde nicht gefunden.")

    def starten(self):
        self.datenbank.datenbank_einrichten()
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
                    self.namen_anzeigen()
                case "2":
                    self.name_bearbeiten(vorhandenen_aendern=False)
                case "3":
                    self.name_loeschen()
                case "4":
                    self.name_bearbeiten(vorhandenen_aendern=True)
                case "5":
                    self.rassen_anzeigen()
                case "6":
                    self.rasse_bearbeiten(vorhandene_aendern=False)
                case "7":
                    self.rasse_loeschen()
                case "8":
                    self.rasse_bearbeiten(vorhandene_aendern=True)
                case "0":
                    break
                case _:
                    print("Wähle eine Nummer aus dem Menü.")


if __name__ == "__main__":
    DatenbankBearbeitung().starten()
