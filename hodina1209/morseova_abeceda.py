abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
    "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]

s_diakritikou = ["Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž"]
bez_diakritiky = ["A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z"]


def odstran_diakritiku(text):
    """Nahradí české znaky s diakritikou za jejich základní ekvivalenty."""
    velky_text = text.upper()
    vysledek = ""
    i = 0

    while i < len(velky_text):
        znak = velky_text[i]
        j = 0
        nalezeno = False

        while j < len(s_diakritikou):
            if s_diakritikou[j] == znak:
                vysledek += bez_diakritiky[j]
                nalezeno = True
                break
            j += 1

        if not nalezeno:
            vysledek += znak

        i += 1

    return vysledek


def preloz_znak(hledany_znak):
    """Vrátí Morseův kód pro zadané písmeno abecedy, nebo prázdný řetězec."""
    i = 0
    while i < len(abeceda):
        if abeceda[i] == hledany_znak:
            return morseovka[i]
        i += 1
    return ""


def zakoduj_vetu(veta):
    """Převede celou větu do Morseovy abecedy s oddělovači / a //."""
    upravena_veta = odstran_diakritiku(veta)
    vysledek = ""
    i = 0

    while i < len(upravena_veta):
        znak = upravena_veta[i]
        if znak == " ":
            vysledek += "/"
        else:
            kod = preloz_znak(znak)
            if kod != "":
                vysledek += kod + "/"
        i += 1

    return vysledek


# Hlavní program
vstup = input("Zadej větu: ")
print(zakoduj_vetu(vstup))