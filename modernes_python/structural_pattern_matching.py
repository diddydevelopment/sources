import sys

def main():
    # SCRIPT: "Wir nehmen die Argumente, die beim Start des Skripts 
    # übergeben werden. sys.argv[0] ist der Dateiname, also starten wir ab [1:]."
    args = sys.argv[1:]

    # SCRIPT: "Jetzt kommt die Magie von match-case. Wir 'matchen' 
    # die gesamte Liste der Argumente."
    match args:
        # Fall 1: Nur das Wort 'start'
        case ["start"]:
            print("Rakete wird gestartet... 🚀")

        # Fall 2: 'move' gefolgt von zwei Werten (Destination)
        case ["move", x, y]:
            print(f"Bewege Objekt nach Koordinaten: X={x}, Y={y}")

        # Fall 3: 'config' mit einem Key-Value Paar (z.B. --set color blue)
        case ["config", "--set", key, value]:
            print(f"Einstellung geändert: {key} ist jetzt {value}")

        # Fall 4: 'delete' mit optionalen Flags
        case ["delete", target, *flags] if "--force" in flags:
            print(f"ERZWUNGENES Löschen von: {target}!")
        case ["delete", target, *flags]:
            print(f"Normales Löschen von: {target}. Flags: {flags}")

        # Wildcard: Wenn nichts passt
        case _:
            print("Fehler: Befehl nicht erkannt!")
            print("Nutze: start, move <x> <y> oder config --set <key> <val>")

# SCRIPT: "Das Beste daran? Wir entpacken die Variablen direkt im Case. 
# Kein manuelles Index-Gezähle wie 'args[1]' mehr nötig!"

if __name__ == "__main__":
    main()