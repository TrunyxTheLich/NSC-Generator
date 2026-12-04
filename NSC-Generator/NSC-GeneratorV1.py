import random
import sqlite3
from DatenbankBefehle import NSCDatenbank
from DatenbankBearbeitung import DatenbankBearbeitung
from NSC_Erstellung import NSCGenerator

def NSC_Generator_starten():
    while True:
        Befehl = input("""
Willkommen zum NSC-Generator!
Dieses Programm erstellt zufällige Namen und Rassen für Nicht-Spieler-Charaktere (NSC) in Rollenspielen.
1 - NSC erstellen
2 - Datenbank bearbeiten
0 - Beenden
Auswahl: """).strip()

        match Befehl:
            case "1":
                Anzahl = input("Wie viele NSC sollen erstellt werden? ").strip()
                if not Anzahl.isdecimal():
                    print("Gib eine gültige Zahl ein.")
                else:
                    for _ in range(int(Anzahl)):
                        NSCGenerator().ausgeben()
                
            case "2":
                DatenbankBearbeitung().starten()

            case "0":
                break

NSC_Generator_starten()