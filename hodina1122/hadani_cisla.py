print("Mysli si celé číslo od 1 do 100.")
print("Po každém mém tipu odpověz:")
print("  v - moje číslo je VĚTŠÍ než tip")
print("  m - moje číslo je MENŠÍ než tip")
print("  s - trefil/a ses SPRÁVNĚ")

dole = 1
nahore = 100
pokusy = 0
odpoved = ""

while odpoved != "s":
    tip = (dole + nahore) // 2
    pokusy = pokusy + 1
    odpoved = input(f"Pokus č. {pokusy}: Můj tip je {tip}. Odpověď (v/m/s): ").strip().lower()

    if odpoved == "v":
        dole = tip + 1
    elif odpoved == "m":
        nahore = tip - 1
    elif odpoved == "s":
        print(f"Výborně! Uhodl jsem to na {pokusy}. pokus.")
    else:
        print("Neplatná odpověď, zadej prosím v, m nebo s.")
        pokusy = pokusy - 1

print(f"Celkový počet pokusů: {pokusy}")