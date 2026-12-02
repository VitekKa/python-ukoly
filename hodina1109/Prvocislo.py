cislo = int(input("Zadejte celé číslo: "))

if cislo <= 1:
  print(f"Číslo {cislo} NENÍ prvočíslo.")
elif cislo == 2 or cislo == 3 or cislo == 5 or cislo == 7:
  print(f"Číslo {cislo} JE prvočíslo.")
elif cislo % 2 == 0 or cislo % 3 == 0 or cislo % 5 == 0 or cislo % 7 == 0:
  print(f"Číslo {cislo} NENÍ prvočíslo.")
else:
  print(f"Číslo {cislo} JE prvočíslo.")