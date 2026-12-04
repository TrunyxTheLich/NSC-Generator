from tkinter import Button, Entry, Label, Tk, Toplevel, messagebox

from DatenbankBefehle import NSCDatenbank


class DatenbankBearbeitung:
    def __init__(self, datenbank=None):
        if datenbank is None:
            datenbank = NSCDatenbank()
            datenbank.datenbank_einrichten()
        self.datenbank = datenbank

    def starten(self, hauptfenster=None):
        if hauptfenster is None:
            self.hauptfenster = Tk()
        else:
            self.hauptfenster = Toplevel(hauptfenster)
        self.hauptfenster.title("Datenbank bearbeiten")

        namen_button = Button(self.hauptfenster, text="Namen bearbeiten", command=self.namen_oeffnen)
        rassen_button = Button(self.hauptfenster, text="Rassen bearbeiten", command=self.rassen_oeffnen)
        schliessen_button = Button(self.hauptfenster, text="Schließen", command=self.hauptfenster.destroy)

        namen_button.grid(row=0, column=0, padx=10, pady=5)
        rassen_button.grid(row=1, column=0, padx=10, pady=5)
        schliessen_button.grid(row=2, column=0, padx=10, pady=5)

        if hauptfenster is None:
            self.hauptfenster.mainloop()

    def namen_oeffnen(self, hauptfenster=None):
        if hauptfenster is None:
            hauptfenster = self.hauptfenster
        editor = DatenbankBearbeitung(self.datenbank)
        editor.bearbeitung_oeffnen(hauptfenster, True)

    def rassen_oeffnen(self, hauptfenster=None):
        if hauptfenster is None:
            hauptfenster = self.hauptfenster
        editor = DatenbankBearbeitung(self.datenbank)
        editor.bearbeitung_oeffnen(hauptfenster, False)

    def bearbeitung_oeffnen(self, hauptfenster, namen_bearbeiten):
        self.fenster = Toplevel(hauptfenster)
        self.namen_bearbeiten = namen_bearbeiten
        self.position = 0

        if namen_bearbeiten:
            self.fenster.title("Namen bearbeiten")
            feldname = "Vorname"
        else:
            self.fenster.title("Rassen bearbeiten")
            feldname = "Rasse"

        self.anzeige = Label(self.fenster, text="", width=32)
        self.status = Label(self.fenster, text="")
        zurueck_button = Button(self.fenster, text="Zurück", command=self.zurueck)
        weiter_button = Button(self.fenster, text="Weiter", command=self.weiter)
        feld_label = Label(self.fenster, text=feldname)
        self.erstes_feld = Entry(self.fenster)
        hinzufuegen_button = Button(self.fenster, text="Hinzufügen", command=self.hinzufuegen)
        aendern_button = Button(self.fenster, text="Ändern", command=self.aendern)
        loeschen_button = Button(self.fenster, text="Löschen", command=self.loeschen)
        schliessen_button = Button(self.fenster, text="Schließen", command=self.fenster.destroy)

        self.anzeige.grid(row=0, column=0, columnspan=3, padx=10, pady=5)
        zurueck_button.grid(row=1, column=0, padx=5, pady=5)
        weiter_button.grid(row=1, column=2, padx=5, pady=5)
        feld_label.grid(row=2, column=0, pady=5)
        self.erstes_feld.grid(row=2, column=1, columnspan=2, padx=5)

        if namen_bearbeiten:
            nachname_label = Label(self.fenster, text="Nachname")
            self.nachname_feld = Entry(self.fenster)
            nachname_label.grid(row=3, column=0, pady=5)
            self.nachname_feld.grid(row=3, column=1, columnspan=2, padx=5)

        hinzufuegen_button.grid(row=4, column=0, padx=5, pady=5)
        aendern_button.grid(row=4, column=1, padx=5, pady=5)
        loeschen_button.grid(row=4, column=2, padx=5, pady=5)
        self.status.grid(row=5, column=0, columnspan=3, padx=10, pady=5)
        schliessen_button.grid(row=6, column=0, columnspan=3, pady=5)
        self.eintraege_laden()

    def eintraege_laden(self):
        if self.namen_bearbeiten:
            self.eintraege = self.datenbank.namen_mit_nummer_abrufen()
        else:
            self.eintraege = self.datenbank.rassen_mit_nummer_abrufen()
        if self.position >= len(self.eintraege):
            self.position = max(0, len(self.eintraege) - 1)
        self.eintrag_anzeigen()

    def eintrag_anzeigen(self):
        self.erstes_feld.delete(0, "end")
        if self.namen_bearbeiten:
            self.nachname_feld.delete(0, "end")

        if not self.eintraege:
            self.anzeige.config(text="Keine Einträge vorhanden.")
            return

        eintrag = self.eintraege[self.position]
        erster_wert = eintrag[1] or ""
        self.erstes_feld.insert(0, erster_wert)
        beschreibung = erster_wert
        if self.namen_bearbeiten:
            nachname = eintrag[2] or ""
            self.nachname_feld.insert(0, nachname)
            beschreibung = erster_wert + " " + nachname

        self.anzeige.config(text=f"{self.position + 1} von {len(self.eintraege)}\n{beschreibung}")

    def zurueck(self):
        if self.position > 0:
            self.position -= 1
            self.status.config(text="")
            self.eintrag_anzeigen()

    def weiter(self):
        if self.position + 1 < len(self.eintraege):
            self.position += 1
            self.status.config(text="")
            self.eintrag_anzeigen()

    def speichern(self, aendern):
        if aendern and not self.eintraege:
            self.status.config(text="Es gibt keinen Eintrag zum Ändern.")
            return

        erster_wert = self.erstes_feld.get().strip()
        nachname = ""
        if self.namen_bearbeiten:
            nachname = self.nachname_feld.get().strip()
        if not erster_wert or (self.namen_bearbeiten and not nachname):
            self.status.config(text="Bitte fülle alle Felder aus.")
            return

        if aendern:
            nummer = self.eintraege[self.position][0]
            if self.namen_bearbeiten:
                gespeichert = self.datenbank.name_aendern(nummer, erster_wert, nachname)
            else:
                gespeichert = self.datenbank.rasse_aendern(nummer, erster_wert)
        else:
            if self.namen_bearbeiten:
                self.datenbank.name_hinzufuegen(erster_wert, nachname)
            else:
                self.datenbank.rasse_hinzufuegen(erster_wert)
            gespeichert = True

        self.eintraege_laden()
        if gespeichert:
            self.status.config(text="Gespeichert.")
        else:
            self.status.config(text="Eintrag nicht gefunden.")

    def hinzufuegen(self):
        self.speichern(False)

    def aendern(self):
        self.speichern(True)

    def loeschen(self):
        if not self.eintraege:
            self.status.config(text="Es gibt keinen Eintrag zum Löschen.")
            return

        eintrag = self.eintraege[self.position]
        nummer = eintrag[0]
        beschreibung = eintrag[1] or ""
        if self.namen_bearbeiten:
            beschreibung += " " + (eintrag[2] or "")

        bestaetigt = messagebox.askyesno(
            title="Eintrag löschen", message=f"„{beschreibung}“ wirklich löschen?",
            parent=self.fenster, default="no"
        )
        if not bestaetigt:
            return

        if self.namen_bearbeiten:
            geloescht = self.datenbank.name_loeschen(nummer)
        else:
            geloescht = self.datenbank.rasse_loeschen(nummer)

        self.eintraege_laden()
        if geloescht:
            self.status.config(text="Gelöscht.")
        else:
            self.status.config(text="Eintrag nicht gefunden.")


if __name__ == "__main__":
    DatenbankBearbeitung().starten()
