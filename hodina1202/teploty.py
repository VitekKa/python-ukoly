def nacti_teploty():
    teploty = []
    vstup = float(input("Zadej teplotu (999 pro konec): "))

    while vstup != 999:
        teploty.append(vstup)
        vstup = float(input("Zadej další teplotu (999 pro konec): "))

    return teploty


def vypis_teploty(teploty):
    i = 0
    while i < len(teploty):
        print(f"Měření č. {i + 1} (index {i}): {teploty[i]} °C")
        i += 1


def spocti_prumer(teploty):
    if len(teploty) == 0:
        return 0.0

    soucet = 0.0
    i = 0
    while i < len(teploty):
        soucet += teploty[i]
        i += 1

    return soucet / len(teploty)


def najdi_maximum(teploty):
    if len(teploty) == 0:
        return None

    maximum = teploty[0]
    i = 1
    while i < len(teploty):
        if teploty[i] > maximum:
            maximum = teploty[i]
        i += 1

    return maximum


def vyber_nad_nulou(teploty):
    kladne = []
    i = 0
    while i < len(teploty):
        if teploty[i] > 0.0:
            kladne.append(teploty[i])
        i += 1

    return kladne


# hlavni cast
data = nacti_teploty()

if len(data) == 0:
    print("Nebyla zadána žádná teplota.")
else:
    vypis_teploty(data)
    prumer = spocti_prumer(data)
    nejvyssi = najdi_maximum(data)
    nad_nulou = vyber_nad_nulou(data)

    print(f"\nPočet měření: {len(data)}")
    print(f"Průměrná teplota: {prumer:.2f} °C")
    print(f"Nejvyšší teplota: {nejvyssi} °C")
    print(f"Teploty nad nulou: {nad_nulou}")