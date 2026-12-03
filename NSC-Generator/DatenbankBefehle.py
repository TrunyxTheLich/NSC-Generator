import sqlite3

# Die Datenbank liegt neben dieser Python-Datei.
DATEIPFAD = __file__.replace("\\", "/")
PROJEKTORDNER = DATEIPFAD.rsplit("/", 1)[0]
DATENBANKPFAD = PROJEKTORDNER + "/NSC Daten.db"

class NSCDatenbank:
    def __init__(self, datenbankpfad=DATENBANKPFAD):
        # Alle Methoden verwenden den Pfad dieses Objekts.
        self.datenbankpfad = datenbankpfad

    def datenbank_einrichten(self):
        # IF NOT EXISTS lässt vorhandene Tabellen und Einträge bestehen.
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            with verbindung:
                verbindung.execute("""
                    CREATE TABLE IF NOT EXISTS Namen (
                        id INT,
                        Vorname TEXT,
                        Nachname TEXT
                    )
                """)
                verbindung.execute("""
                    CREATE TABLE IF NOT EXISTS Rassen (
                        id INT,
                        Rassen TEXT
                    )
                """)
        finally:
            verbindung.close()


    def name_hinzufuegen(self, vorname, nachname):
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            # Der with-Block speichert die Änderung bei Erfolg.
            # Die Fragezeichen werden mit den Werten aus dem Tupel befüllt.
            with verbindung:
                verbindung.execute("""
                    INSERT INTO Namen (id, Vorname, Nachname)
                    SELECT COALESCE(MAX(id), 0) + 1, ?, ? FROM Namen
                """, (vorname, nachname))
        finally:
            verbindung.close()


    def rasse_hinzufuegen(self, rasse):
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            with verbindung:
                verbindung.execute("""
                    INSERT INTO Rassen (id, Rassen)
                    SELECT COALESCE(MAX(id), 0) + 1, ? FROM Rassen
                """, (rasse,))
        finally:
            verbindung.close()


    def namen_abrufen(self):
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            # Jede Zeile enthält ein Tupel aus Vor- und Nachname.
            return verbindung.execute(
                "SELECT Vorname, Nachname FROM Namen ORDER BY id"
            ).fetchall()
        finally:
            verbindung.close()


    def rassen_abrufen(self):
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            zeilen = verbindung.execute("SELECT Rassen FROM Rassen ORDER BY id").fetchall()
            # Jede Datenbankzeile enthält genau einen Wert. Gib nur diesen zurück.
            return [rasse for (rasse,) in zeilen]
        finally:
            verbindung.close()

    def namen_mit_nummer_abrufen(self):
        return self._eintraege_abrufen(
            "SELECT rowid, Vorname, Nachname FROM Namen ORDER BY rowid"
        )

    def rassen_mit_nummer_abrufen(self):
        return self._eintraege_abrufen(
            "SELECT rowid, Rassen FROM Rassen ORDER BY rowid"
        )

    def name_aendern(self, nummer, vorname, nachname):
        return self._eintrag_aendern(
            "UPDATE Namen SET Vorname = ?, Nachname = ? WHERE rowid = ?",
            (vorname, nachname, nummer),
        )

    def rasse_aendern(self, nummer, rasse):
        return self._eintrag_aendern(
            "UPDATE Rassen SET Rassen = ? WHERE rowid = ?",
            (rasse, nummer),
        )

    def name_loeschen(self, nummer):
        return self._eintrag_aendern(
            "DELETE FROM Namen WHERE rowid = ?", (nummer,)
        )

    def rasse_loeschen(self, nummer):
        return self._eintrag_aendern(
            "DELETE FROM Rassen WHERE rowid = ?", (nummer,)
        )

    def _eintraege_abrufen(self, sql):
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            return verbindung.execute(sql).fetchall()
        finally:
            verbindung.close()

    def _eintrag_aendern(self, sql, werte):
        verbindung = sqlite3.connect(self.datenbankpfad)
        try:
            with verbindung:
                cursor = verbindung.execute(sql, werte)
                return cursor.rowcount == 1
        finally:
            verbindung.close()
