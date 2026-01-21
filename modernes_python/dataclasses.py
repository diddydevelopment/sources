from dataclasses import dataclass, field

# SCRIPT: "Schreibt ihr noch mühsam __init__, __repr__ und __eq__ Methoden? 
# Data Classes nehmen euch diese Arbeit ab."

@dataclass(frozen=False)
class Video:
    titel: str
    länge: int
    tags: list[str] = field(default_factory=list)
    
    # SCRIPT: "Wir definieren einfach die Typen. Python generiert automatisch 
    # eine schöne Ausgabe und die Logik zum Vergleichen von Objekten."

vid1 = Video("Pathlib Tutorial", 600, ["Python", "Modern"])
vid2 = Video("Pathlib Tutorial", 600, ["Python", "Modern"])

print(vid1) # SCRIPT: "Schaut euch diese saubere Repräsentation an!"
print(vid1 == vid2) # True! SCRIPT: "Vergleiche funktionieren sofort nach Werten."