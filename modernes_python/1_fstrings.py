name = 'Peter'
f1 = 3.62344
f2 = 1.23
i1 = 52452

# old school
print('Hallo User '+name+': f1 = '+str(f1)+' f2 = '+str(f2))

# weniger aber immer noch old school
print('Hallo User %s: \t f1 = %.2f \t f2 = %.2f' % (name,f1,f2))

# f string macht es übersichtlicher
print(f"Hallo User {name}: {f1}")
print(f"Hallo User {name}: f1={f1} | {f2=}") # debug Schreibweise ist bequem

# operatoren (und auch function calls sind möglich)
print(f"Hallo User {name}: {f1+f2}")

# formatierung ist super einfach
print(f"{'Name':<10} | {'f1':>6} | {'f2':>6}") 
print(f"{name:<10} | {f1:>6} | {f2:>6}") # nicht ganz perfektes Beispiel
print(f"{name:<10} | {f1:>6.3} | {f2:>6}") # sweet, alles passt rein
print(f"{name:<10} | {f1:>06.3} | {f2:>6}") # sogar leading 0 sind möglich

print(f"{name:<10} | {f1:^20.3} | {f2:>10}") # mittig zentrierung als schöne Tabelle

print(f"{name:<10} | {f1:^20.3} | {f2:>10} | {i1:b} | {i1:x}") # als binaer und hex formatiert

# datum formatieren
from datetime import datetime
now = datetime.now()
print(f"Current time: {now:%Y-%m-%d %H:%M:%S}")
