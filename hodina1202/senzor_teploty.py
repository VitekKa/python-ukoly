def nacti_teploty(pocet_dni=7):
    teploty = []
    den = 1
    while den <= pocet_dni:
        teplota = float(input(f"Zadej teplotu pro {den}. den: "))
        teploty.append(teplota)
        den += 1
    return teploty


def prumerna_teplota(teploty):
    if len(teploty) == 0:
        return 0.0
    soucet = 0.0
    i = 0
    while i < len(teploty):
        soucet += teploty[i]
        i += 1
    return soucet / len(teploty)


def nejnizsi_teplota(teploty):
    if len(teploty) == 0:
        return None
    minimum = teploty[0]
    i = 1
    while i < len(teploty):
        if teploty[i] < minimum:
            minimum = teploty[i]
        i += 1
    return minimum


def pocet_podprumernych(teploty, prumer):
    pocet = 0
    i = 0
    while i < len(teploty):
        if teploty[i] < prumer:
            pocet += 1
        i += 1
    return pocet


def pocet_nadprumernych(teploty, prumer):
    pocet = 0
    i = 0
    while i < len(teploty):
        if teploty[i] > prumer:
            pocet += 1
        i += 1
    return pocet


# Hlavní program
denni_teploty = nacti_teploty(7)

prumer = prumerna_teplota(denni_teploty)
minimum = nejnizsi_teplota(denni_teploty)
podprumer = pocet_podprumernych(denni_teploty, prumer)
nadprumer = pocet_nadprumernych(denni_teploty, prumer)

print(f"\nPrůměrná týdenní teplota: {prumer:.2f} °C")
print(f"Nejnižší naměřená teplota: {minimum} °C")
print(f"Počet podprůměrných dnů: {podprumer}")
print(f"Počet nadprůměrných dnů: {nadprumer}")