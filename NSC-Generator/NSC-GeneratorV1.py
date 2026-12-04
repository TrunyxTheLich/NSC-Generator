import sqlite3
import random
from tkinter import Button, Tk
from DatenbankBearbeitung import DatenbankBearbeitung
from DatenbankBefehle import NSCDatenbank
from NSC_Erstellung import NSCGenerator


def starten():
    NSCDatenbank().datenbank_einrichten()

    fenster = Tk()
    fenster.title("NSC-Generator")

    def nsc_fenster_oeffnen():
        NSCGenerator().fenster_oeffnen(fenster)

    def datenbank_fenster_oeffnen():
        DatenbankBearbeitung().starten(fenster)

    nsc_button = Button(fenster, text="NSCs erstellen", command=nsc_fenster_oeffnen)
    datenbank_button = Button(fenster, text="Datenbank bearbeiten", command=datenbank_fenster_oeffnen)
    beenden_button = Button(fenster, text="Beenden", command=fenster.destroy)

    nsc_button.grid(row=0, column=0, padx=10, pady=5)
    datenbank_button.grid(row=1, column=0, padx=10, pady=5)
    beenden_button.grid(row=2, column=0, padx=10, pady=5)
    fenster.mainloop()


starten()
