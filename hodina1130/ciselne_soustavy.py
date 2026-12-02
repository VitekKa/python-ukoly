def cislo_na_text(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"


def preved_soustavu(cislo, zaklad):
    #neplatny vstupy
    if cislo < 0:
        return None
    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None

    #nula
    if cislo == 0:
        return "0"

    vysledek = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        cifra = cislo_na_text(zbytek)
        vysledek = cifra + vysledek
        cislo = cislo // zaklad

    return vysledek


# hlavni telo programu
print("DEC     |     BIN       |     OCT       |     HEX")
print("----------------------------------------------------")

cislo = 0
max_cislo = 16

while cislo <= max_cislo:
    dec_hodnota = preved_soustavu(cislo, 10)
    bin_hodnota = preved_soustavu(cislo, 2)
    oct_hodnota = preved_soustavu(cislo, 8)
    hex_hodnota = preved_soustavu(cislo, 16)

    print(dec_hodnota + "\t|\t" + bin_hodnota + "\t|\t" + oct_hodnota + "\t|\t" + hex_hodnota)
    cislo = cislo + 1

print("----------------------------------------------------")
#chybove stavy
print("Test neplatného čísla:", preved_soustavu(-5, 2))
print("Test neplatného základu:", preved_soustavu(10, 5))