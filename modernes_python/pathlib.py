from pathlib import Path

# SCRIPT: "Vergesst os.path.join und komplizierte String-Manipulationen. 
# Mit pathlib wird alles objektorientiert und intuitiv."

# 1. Pfad erstellen (funktioniert auf Windows & Mac/Linux gleich!)
ordner = Path("mein_projekt") / "daten"
dateiname = ordner / "tutorial.txt"

# SCRIPT: "Der Slash-Operator '/' verbindet Pfade sicher, 
# egal welches Betriebssystem ihr nutzt."

# 2. Prüfen und Ordner erstellen
if not ordner.exists():
    ordner.mkdir(parents=True)
    print(f"Ordner {ordner} wurde erstellt.")

# 3. Datei schreiben und lesen ohne 'with open' Boilerplate
dateiname.write_text("Hallo Python-Fans!")
inhalt = dateiname.read_text()

# SCRIPT: "Kein manuelles 'open' oder 'close' mehr nötig für einfache Operationen. 
# Mit .read_text() erledigen wir alles in einer Zeile."

print(f"Inhalt: {inhalt}")
print(f"Dateiendung: {dateiname.suffix}") # .txt
print(f"Dateiname ohne Endung: {dateiname.stem}") # tutorial