def vykresli_ctverec(strana: int) -> None:
    for _ in range(strana):
        print("*" * strana)


def vykresli_obdelnik(sirka: int, vyska: int) -> None:
    for _ in range(vyska):
        print("*" * sirka)


def vykresli_nevyplneny_obdelnik(sirka: int, vyska: int) -> None:
    if vyska <= 0 or sirka <= 0:
        return
    if vyska == 1:
        print("*" * sirka)
        return
    if sirka == 1:
        for _ in range(vyska):
            print("*")
        return

    print("*" * sirka)
    for _ in range(vyska - 2):
        print("*" + " " * (sirka - 2) + "*")
    print("*" * sirka)


def vykresli_pravouhly_trojuhelnik(velikost: int) -> None:
    for i in range(1, velikost + 1):
        print("*" * i)


def vykresli_rovnoramenny_trojuhelnik(zakladna: int) -> None:
    if zakladna <= 0:
        return
    
    if zakladna % 2 == 0:
        zakladna += 1

    for hvezdicky in range(1, zakladna + 1, 2):
        mezery = (zakladna - hvezdicky) // 2
        print(" " * mezery + "*" * hvezdicky)


def nacti_kladne_cislo(dotaz: str) -> int:
    while True:
        try:
            hodnota = int(input(dotaz))
            if hodnota > 0:
                return hodnota
            print("Zadej prosím kladné celé číslo větší než 0.")
        except ValueError:
            print("Neplatný vstup, zadej celé číslo.")


def main() -> None:
    print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

    while True:
        print()
        typ = input("Jaký obrazec chceš vykreslit? c(čtverec), o(obdelník), on(nevyplněný obdelník), tp(pravoýhlý trojúhelník), tr(rovnoramenný trojúhelník): ").strip().lower()
        print()

        if typ == "c":
            strana = nacti_kladne_cislo("Jak velká má být jeho strana? ")
            print()
            vykresli_ctverec(strana)
        elif typ == "o":
            a = nacti_kladne_cislo("Jaká má být strana a (šířka)? ")
            b = nacti_kladne_cislo("Jaká má být strana b (výška)? ")
            print()
            vykresli_obdelnik(a, b)
        elif typ == "on":
            a = nacti_kladne_cislo("Jaká má být strana a (šířka)? ")
            b = nacti_kladne_cislo("Jaká má být strana b (výška)? ")
            print()
            vykresli_nevyplneny_obdelnik(a, b)
        elif typ == "tp":
            vyska = nacti_kladne_cislo("Jak vysoký má být? ")
            print()
            vykresli_pravouhly_trojuhelnik(vyska)
        elif typ == "tr":
            zakladna = nacti_kladne_cislo("Jak dlouhá má být základna? ")
            print()
            vykresli_rovnoramenny_trojuhelnik(zakladna)
        else:
            print("Neznámý obrazec. Zkus zadat: c, o, on, tp nebo tr.")

        print()
        pokracovat = input("Chceš vykreslit další obrazec? ").strip().lower()
        if pokracovat != "ano":
            break

    print("DĚKUJI ZA POUŽITÍ PROGRAMU")


if __name__ == "__main__":
    main()