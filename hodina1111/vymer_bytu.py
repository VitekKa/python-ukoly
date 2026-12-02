def vypocet_obsahu(a, b):
    #kontrola
    if a < 0 or b < 0:
        return None
    obsah= a * b
    return obsah

#main

print("Výpočet výměry bytu")
print("*********************")

pocet_mistnosti = int(input("zadej počet místností: "))

while mistnost <= pocet_mistnosti:
    print(f"Zadej rozměry {mistnost}. mistnosti")
    strana_a = float(input ("Zadej rozměr a"))
    strana_b = float(input ("Zadej rozměr b"))
    obsah_mistnosti = vypocet_obsahu(strana_a, strana_b)
    obsah = vypocet_obsahu(strana_a, strana_b)
    if obsah_mistnosti != None:
        obsah += obsah_mistnosti
        mistnost += 1

if pocet_mistnosti>0:
    print(f"Celková výměna bytu je: {obsah}")
else:
    print(f"Zadej kladný počet místností")