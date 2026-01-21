import asyncio
import time

# SCRIPT: "Asyncio erlaubt es uns, Aufgaben gleichzeitig zu erledigen, 
# ohne auf Threads zurückgreifen zu müssen. Denkt an einen Koch, 
# der Wasser aufsetzt und währenddessen Gemüse schneidet."

async def koche_wasser():
    print("Wasser aufgesetzt...")
    await asyncio.sleep(2) # Simuliert Wartezeit
    print("Wasser kocht!")
    return "Heißes Wasser"

async def schneide_gemüse():
    print("Gemüse schneiden...")
    await asyncio.sleep(1)
    print("Gemüse fertig!")
    return "Gemüse"

def koche_wasser_sync():
    print("Wasser aufgesetzt...")
    time.sleep(2) # Simuliert Wartezeit
    print("Wasser kocht!")
    return "Heißes Wasser"

def schneide_gemüse_sync():
    print("Gemüse schneiden...")
    time.sleep(1)
    print("Gemüse fertig!")
    return "Gemüse"


async def main():
    start = time.perf_counter()
    
    # SCRIPT: "Mit asyncio.gather führen wir beide Coroutinen parallel aus."
    ergebnisse = await asyncio.gather(koche_wasser(), schneide_gemüse())
    
    ende = time.perf_counter()

    print(f"Fertig in {ende - start:.2f} Sekunden.")
    print(f"Ergebnisse: {ergebnisse}")

    # sync ist langsamer (3s)

    start = time.perf_counter()
    
    # SCRIPT: "Mit asyncio.gather führen wir beide Coroutinen parallel aus."
    ergebnisse = koche_wasser_sync(), schneide_gemüse_sync()
    
    ende = time.perf_counter()

    print(f"Fertig in {ende - start:.2f} Sekunden.")
    print(f"Ergebnisse: {ergebnisse}")




# SCRIPT: "Der Einstiegspunkt ist immer asyncio.run()."
asyncio.run(main())