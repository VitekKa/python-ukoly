
Seznam = [3, -1, -5, 8, 9, -2, 4, 12]
Filtr = [9, 8, -2, 6, 3, 15]

def vyber_spolecne(seznam, filtr):
    spolecne = []
    i = 0
    # prochazeni seznamu
    while i < len(seznam):
        # filtr
        if seznam[i] in filtr:
            spolecne.append(seznam[i])
        i += 1
    return spolecne

# vysledek
vysledek = vyber_spolecne(Seznam, Filtr)
print("Hodnoty, které jsou v obou seznamech:", vysledek)