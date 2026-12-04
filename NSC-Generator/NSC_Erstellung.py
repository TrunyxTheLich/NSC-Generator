import random
from DatenbankBefehle import NSCDatenbank


class NSCGenerator:
    def __init__(self):
        datenbank = NSCDatenbank()
        namen = datenbank.namen_abrufen()
        self.vornamen = [vorname.strip() for vorname, _ in namen if vorname and vorname.strip()]
        self.nachnamen = [nachname.strip() for _, nachname in namen if nachname and nachname.strip()]
        self.rassen = [rasse.strip() for rasse in datenbank.rassen_abrufen()if rasse and rasse.strip()]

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



