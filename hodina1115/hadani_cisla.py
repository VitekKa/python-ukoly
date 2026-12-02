import random

tajne_cislo = random.randint(1, 20)
max_pokusu = 5
pokusy = 0
uhodnuto = False

print("Vítej ve hře Hádej číslo!")
print(f"Myslím si celé číslo od 1 do 20. Máš na něj maximálně {max_pokusu} pokusů.")

while pokusy < max_pokusu and not uhodnuto:
    tip = int(input("Zadej svůj tip (1-20): "))

    if tip < 1 or tip > 20:
        print("Zadal jsi číslo mimo rozsah (1–20)!")
        continue

    pokusy += 1

    if tip < tajne_cislo:
        print("Moje číslo je VĚTŠÍ!")
    elif tip > tajne_cislo:
        print("Moje číslo je MENŠÍ!")
    else:
        uhodnuto = True

if uhodnuto:
    print(f"Gratuluji! Uhodl jsi číslo {tajne_cislo} na {pokusy}. pokus.")
else:
    print(f"Bohužel ti došly pokusy! Tajné číslo bylo {tajne_cislo}.")