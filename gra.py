import random

# Część 1: wczytaj_liczbe i wybierz_ustawienia

def wczytaj_liczbe(komunikat, minimum, maksimum):
    while True:
        tekst = input(komunikat).strip()
        if tekst.isdigit() and minimum <= int(tekst) <= maksimum:
            return int(tekst)
        print(f"Błąd: podaj liczbę od {minimum} do {maksimum}.")


def wybierz_ustawienia():
    dlugosc = wczytaj_liczbe("Długość ciągu do odgadnięcia (1-10): ", 1, 10)
    proby = wczytaj_liczbe("Liczba prób (1-20): ", 1, 20)
    return dlugosc, proby

# Część 2: losuj_sekwencje, wczytaj_probe, sprawdz i pokaz_wynik
def losuj_sekwencje(n):
    return [random.randint(0, 9) for _ in range(n)]


def wczytaj_probe(n):
    while True:
        tekst = input(f"Podaj {n} cyfr (0-9), np. 1234: ").strip().replace(" ", "")
        if len(tekst) == n and tekst.isdigit():
            return [int(c) for c in tekst]
        print(f"Błąd: wpisz dokładnie {n} cyfr.")


def sprawdz(sekwencja, proba):
    # True = cyfra na właściwym miejscu
    return [s == p for s, p in zip(sekwencja, proba)]


def pokaz_wynik(proba, trafienia):
    cyfry = " ".join(str(c) for c in proba)
    znaczniki = " ".join("^" if t else "x" for t in trafienia)
    print(f"  Twoja próba: {cyfry}")
    print(f"  Wynik:       {znaczniki}")
# Część 3: main
def main():
    DLUGOSC, PROBY = wybierz_ustawienia()
    sekwencja = losuj_sekwencje(DLUGOSC)
    print(f"Odgadnij sekwencję {DLUGOSC} cyfr (0-9). Masz {PROBY} prób.")
    print("^ = dobra cyfra na dobrym miejscu, x = zła\n")

    for numer in range(1, PROBY + 1):
        print(f"Próba {numer}/{PROBY}")
        proba = wczytaj_probe(DLUGOSC)
        trafienia = sprawdz(sekwencja, proba)
        pokaz_wynik(proba, trafienia)

        if all(trafienia):
            print(f"\nBrawo! Odgadłeś sekwencję w {numer}. próbie!")
            return
        print()

    print("Koniec prób! Prawidłowa sekwencja to:", " ".join(map(str, sekwencja)))


main()