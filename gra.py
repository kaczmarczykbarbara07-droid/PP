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

# Część 3: main