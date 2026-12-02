import urllib.request
URL = "https://voskh.cz/envirotyden/index.php?lokalita=kutnahora"

odpoved = urllib.request.urlopen(URL)
pocet_dnu = 0
celkem_srazky = 0
maximalni_srazka = 0.0  # Tady si budeme pamatovat největší srážku

radek = odpoved.readline()

while bool(radek):
    text = radek.decode("utf-8").strip()
    if text:  # Ochrana proti prázdným řádkům
        srazka = float(text)
        if srazka >= 0:
            celkem_srazky += srazka
            pocet_dnu += 1
            
            # Zde zkontrolujeme, jestli aktuální srážka není větší než dosavadní maximum
            if srazka > maximalni_srazka:
                maximalni_srazka = srazka
                
    radek = odpoved.readline()

odpoved.close()

if pocet_dnu > 0:
    print("Průměrné srážky:", celkem_srazky / pocet_dnu)
else:
    print("Žádná data k dispozici.")

print("Největší srážka byla:", maximalni_srazka)
