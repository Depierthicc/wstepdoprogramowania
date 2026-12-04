#5.7
bufor = ""

with open("we7.txt", "r", encoding="utf-8") as we7, open("wy7.txt", "w", encoding="utf-8") as wy7:
    for linijka in we7:
        linijka = linijka.strip()
        if not linijka:
            continue
        if linijka[0].isupper():
            if bufor:
                wy7.write(f"({len(bufor)}){bufor}\n")
            bufor = linijka
        else:
            if bufor:
                bufor += " " + linijka
    if bufor:
        wy7.write(f"({len(bufor)}){bufor}\n")

#5.18
import re


def policz_stosunek(tekst):
    ile_o = tekst.count("ó")
    ile_u = tekst.count("u")
    ile_h = tekst.count("h")
    ile_ch = tekst.count("ch")
    ile_rz = tekst.count("rz")
    ile_z = tekst.count("ż")

    stosunek_ou = ile_o / ile_u if ile_u > 0 else None
    stosunek_rz_z = ile_rz / ile_z if ile_z > 0 else None
    stosunek_ch_h = ile_ch / ile_h if ile_h > 0 else None

    return {
        "ó_do_u": stosunek_ou,
        "rz_do_ż": stosunek_rz_z,
        "ch_do_h": stosunek_ch_h,
    }


def licz_zdania(tekst):
    samogloski = "aąeęioóuyAĄEĘIOÓUY"
    zdania = re.split(r"[.!?]+", tekst)
    licznik = 0

    for zdanie in zdania:
        zdanie = zdanie.strip()
        if zdanie and zdanie[0] in samogloski:
            licznik += 1

    return licznik


def statystyka_znakow(tekst):
    litery = sum(1 for znak in tekst if znak.isalpha())
    cyfry = sum(1 for znak in tekst if znak.isdigit())
    interpunkcja = sum(1 for znak in tekst if znak in ".,:;!?")
    telefony = re.findall(r"\b\d{3}-\d{3}-\d{3}\b", tekst)

    return {
        "litery": litery,
        "cyfry": cyfry,
        "interpunkcja": interpunkcja,
        "telefony": telefony,
    }


with open("tekst.txt", "r", encoding="utf-8") as wejscie, open("wyniki.txt", "w", encoding="utf-8") as wyniki:
    oryginalny_tekst = wejscie.read()
    tekst_male = oryginalny_tekst.lower()

    stosunki = policz_stosunek(tekst_male)
    ile_zdan = licz_zdania(oryginalny_tekst)
    statystyki = statystyka_znakow(oryginalny_tekst)

    wyniki.write(f"Stosunek 'ó' do 'u': {stosunki['ó_do_u']}\n")
    wyniki.write(f"Stosunek 'rz' do 'ż': {stosunki['rz_do_ż']}\n")
    wyniki.write(f"Stosunek 'ch' do 'h': {stosunki['ch_do_h']}\n")
    wyniki.write(f"Zdania zaczynajace sie od samogloski: {ile_zdan}\n")
    wyniki.write(f"Litery: {statystyki['litery']}\n")
    wyniki.write(f"Cyfry: {statystyki['cyfry']}\n")
    wyniki.write(f"Interpunkcja: {statystyki['interpunkcja']}\n")
    wyniki.write(f"Numery telefonow: {', '.join(statystyki['telefony']) if statystyki['telefony'] else 'brak'}\n")

#6.15
class NieLiczbaError(Exception):
    pass
class NieRzeczywistaError(Exception):
    pass
class PozaZakresemError(Exception):
    pass


def sprawdz_liczbe(zmienna, min_value, max_value):
    try:
        z = complex(zmienna.strip())
    except ValueError:
            raise NieLiczbaError(f"{zmienna} nie jest liczbą.")
    if z.imag != 0:
        raise NieRzeczywistaError(f"{zmienna} nie jest liczbą rzeczywistą.")

    liczba = z.real
    if not(min_value <= liczba <= max_value):
        raise PozaZakresemError(f"{liczba} jest poza zakresem [{min_value}, {max_value}].")
    return liczba

def wczytaj_liczby(n, min_value, max_value):
    lista_liczb = []
    for i in range(n):
        while True:
            try:
                zmienna = input(f"Wprowadź liczbę rzeczywistą {i+1}/{n} w zakresie [{min_value}, {max_value}]: ")
                liczba = sprawdz_liczbe(zmienna, min_value, max_value)
                lista_liczb.append(liczba)
                break
            except (NieLiczbaError, NieRzeczywistaError, PozaZakresemError) as e:
                print(e)
            except KeyboardInterrupt:
                print("\nPrzerwanie z klawiatury zignorowane. Wpisz liczbę ponownie.")
    return lista_liczb

#6.55
def potega_trzecia(n):
    for arg in range(1, n + 1):
        yield arg ** 3
def zbierz_pary(n):
    wyniki = []
    for arg, value in zip(range(1, n + 1), potega_trzecia(n)):
        wyniki.append([arg, value])
    return wyniki


n = int(input("Podaj n: "))
tablica = zbierz_pary(n)
print(tablica)

#4.33
import random


def generuj_liste(n, min_val, max_val):
    return [random.randint(min_val, max_val) for _ in range(n)]


def max_modul(lista):
    if not lista:
        return None
    val, idx = max(((abs(x), i) for i, x in enumerate(lista)))
    return lista[idx], idx


def czy_wszystkie_parzyste(lista):
    return all(x % 2 == 0 for x in lista)


tab = generuj_liste(5, -10, 10)
print("Lista:", tab)
print("Max moduł (wartość, indeks):", max_modul(tab))
print("Wszystkie parzyste:", czy_wszystkie_parzyste(tab))

#6.34
suma_poteg = lambda x: x + x**2 + x**3

n = random.randint(1, 10)
wyniki = {}

for arg in range(1, n + 1):
    wyniki[arg] = suma_poteg(arg)

print("n =", n)
print("Słownik:", wyniki)

#3.1.10
n = int(input("Rozmiar N (3-12): "))
od_ascii = int(input("Od ASCII (32-127): "))
do_ascii = int(input("Do ASCII (32-127): "))

M = []
suma = 0

for _ in range(n):
    wiersz = []
    for _ in range(n):
        kod = random.randint(od_ascii, do_ascii)
        znak = chr(kod)
        wiersz.append(znak)

        if znak.isdigit():
            suma += int(znak)

    M.append(wiersz)

print("\nMacierz:")
for wiersz in M:
    for znak in wiersz:
        print(znak, end=" ")
    print()

print("Suma cyfr:", suma)