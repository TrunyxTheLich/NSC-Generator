import random
from tkinter import Button, Entry, Label, Tk, Toplevel
from DatenbankBefehle import NSCDatenbank


class NSCGenerator:
    def __init__(self):
        self.datenbank = NSCDatenbank()
        self.daten_laden()

    def daten_laden(self):
        namen = self.datenbank.namen_abrufen()
        self.vornamen = [vorname.strip() for vorname, _ in namen if vorname and vorname.strip()]
        self.nachnamen = [nachname.strip() for _, nachname in namen if nachname and nachname.strip()]
        self.rassen = [rasse.strip() for rasse in self.datenbank.rassen_abrufen() if rasse and rasse.strip()]

    def _zufallseintrag(self, eintraege):
        if not eintraege:
            return None

        # randint schließt beide Grenzen ein.
        zufallsindex = random.randint(0, len(eintraege) - 1)
        return eintraege[zufallsindex]

    def random_vorname(self):
        return self._zufallseintrag(self.vornamen)

    def random_nachname(self):
        return self._zufallseintrag(self.nachnamen)

    def random_name(self):
        if not self.vornamen or not self.nachnamen:
            return None

        return self.random_vorname() + " " + self.random_nachname()

    def random_rasse(self):
        return self._zufallseintrag(self.rassen)

    def ausgeben(self):
        vollstaendiger_name = self.random_name()
        if vollstaendiger_name is None:
            print("Für einen vollständigen Namen brauchst du mindestens einen Vor- und einen Nachnamen.")
            return

        rasse = self.random_rasse()
        if rasse is None:
            print("In der Datenbank sind keine Rassen gespeichert.")
            return

        print(f"{vollstaendiger_name} – {rasse}")

    def fenster_oeffnen(self, hauptfenster=None):
        if hauptfenster is None:
            fenster = Tk()
        else:
            fenster = Toplevel(hauptfenster)
        fenster.title("NSCs erstellen")

        self.ergebnisse = []
        self.seite = 0

        # Erst die Elemente erstellen, dann mit grid() anordnen.
        anzahl_label = Label(fenster, text="Anzahl NSCs")
        self.anzahl_feld = Entry(fenster, width=8)
        self.anzahl_feld.insert(0, "1")
        wuerfel_button = Button(fenster, text="Würfeln", command=self.wuerfeln)
        self.ausgabe = Label(fenster, text="", justify="left")
        self.status = Label(fenster, text="")
        zurueck_button = Button(fenster, text="Zurück", command=self.zurueck)
        weiter_button = Button(fenster, text="Weiter", command=self.weiter)
        kopieren_button = Button(fenster, text="Namen kopieren", command=self.namen_kopieren)
        schliessen_button = Button(fenster, text="Schließen", command=fenster.destroy)

        anzahl_label.grid(row=0, column=0, padx=10, pady=5)
        self.anzahl_feld.grid(row=0, column=1, padx=10, pady=5)
        wuerfel_button.grid(row=1, column=0, columnspan=2, pady=5)
        self.ausgabe.grid(row=2, column=0, columnspan=2, padx=10, pady=5)
        self.status.grid(row=3, column=0, columnspan=2, padx=10)
        zurueck_button.grid(row=4, column=0, padx=10, pady=5)
        weiter_button.grid(row=4, column=1, padx=10, pady=5)
        kopieren_button.grid(row=5, column=0, padx=10, pady=5)
        schliessen_button.grid(row=5, column=1, padx=10, pady=5)

        if hauptfenster is None:
            fenster.mainloop()

    def wuerfeln(self):
        eingabe = self.anzahl_feld.get().strip()
        if not eingabe.isdecimal() or len(eingabe) > 4 or not 1 <= int(eingabe) <= 1000:
            self.status.config(text="Gib eine Anzahl zwischen 1 und 1000 ein.")
            return

        self.daten_laden()
        self.ergebnisse = []
        self.seite = 0
        for _ in range(int(eingabe)):
            name = self.random_name()
            rasse = self.random_rasse()
            if name is None or rasse is None:
                self.ausgabe.config(text="")
                self.status.config(text="Speichere zuerst Namen und mindestens eine Rasse.")
                return
            self.ergebnisse.append((name, rasse))
        self.ergebnisse_anzeigen()

    def ergebnisse_anzeigen(self):
        # Das Label zeigt bis zu zehn Ergebnisse pro Seite.
        start = self.seite * 10
        ende = min(start + 10, len(self.ergebnisse))
        zeilen = []
        for name, rasse in self.ergebnisse[start:ende]:
            zeilen.append(f"{name} – {rasse}")
        text = "\n".join(zeilen)
        self.ausgabe.config(text=text)
        self.status.config(text=f"NSCs {start + 1} bis {ende} von {len(self.ergebnisse)}")

    def namen_kopieren(self):
        if not self.ergebnisse:
            self.status.config(text="Würfle zuerst einen NSC.")
            return

        namen = []
        for name, rasse in self.ergebnisse:
            namen.append(name)

        # Tkinter schreibt den Text in die Zwischenablage.
        self.ausgabe.clipboard_clear()
        self.ausgabe.clipboard_append("\n".join(namen))
        self.status.config(text=f"Kopierte Namen: {len(namen)}")

    def zurueck(self):
        if self.seite > 0:
            self.seite -= 1
            self.ergebnisse_anzeigen()

    def weiter(self):
        if (self.seite + 1) * 10 < len(self.ergebnisse):
            self.seite += 1
            self.ergebnisse_anzeigen()


if __name__ == "__main__":
    NSCDatenbank().datenbank_einrichten()
    NSCGenerator().fenster_oeffnen()
