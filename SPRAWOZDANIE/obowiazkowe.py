#ZADANIA OBOWIAZKOWE

#5.1a
# def zamien_wielkosc_liter(znak: str):
#     if znak.isupper():
#         return znak.lower()
#     else:
#         return znak.upper()
#     return znak

# def main():
#     with(
#         open("wiersz.txt", 'r') as odczyt,
#         open("wynik.txt", "w") as zapis,
#     ):
#         while True:
#             znak = odczyt.read(1)
#             if not znak:
#                 break
#             zapis.write(zamien_wielkosc_liter(znak))

# if __name__ == "__main__":
#     main()

# #5.2
# with(
#     open("paryliczb.txt", 'r') as liczby,
#     open("dodatnie.txt", "w") as dodatnie,
#     open("ujemne.txt", "w") as ujemne,
# ):
#     for linia in liczby:
#         a, b = map(float, linia.split())
#         if a > 0 and b > 0:
#             dodatnie.write(f"{a} {b}\n")
#         elif a < 0 and b < 0:
#             ujemne.write(f"{a} {b}\n")

# #5.3
# with open("we3.txt", "r") as we3:
#     linie = [linia.strip() for linia in we3.readlines()]
#     suma = sum(int(linia) for linia in linie)
#     print(suma)

#     dodatnie = [x for x in linie if int(x) > 0]
#     ujemne = [x for x in linie if int(x) < 0]

#     if linie:
#         print(min(dodatnie))
#         print(max(ujemne))

# sortowanie = sorted(linie, key=int)
# print(sortowanie)

# #5.4
# def sprawdz_wiersz(wiersz: str):
#     poziom = 0
#     for znak in wiersz:
#         if znak == '(':
#             poziom += 1
#         elif znak == ')':
#             poziom -= 1
#             if poziom < 0:
#                 return False
#     return poziom == 0

# with open("we4.txt", "r") as we4:
#     for linia in we4:
#         czysty_wiersz = linia.strip()
#         if not czysty_wiersz.strip():
#             continue
#         wynik = sprawdz_wiersz(czysty_wiersz)
#         print("TRUE") if wynik else print("FALSE")

# #6.11

# class NieLiczba(Exception): pass
# class NieCalkowita(Exception): pass
# class BrakDanych(Exception): pass

# def pobierz_int(s):
#     s = s.strip()
#     try:
#         return int(s)
#     except ValueError:
#         try:
#             float(s)
#             raise NieCalkowita("Nie jest całkowita")
#         except ValueError:
#             raise NieLiczba("Nie jest liczbą")

# try:
#     n = pobierz_int(input("Ile liczb: "))
#     if n <= 0:
#         raise BrakDanych("Brak danych")

#     tab = []
#     while len(tab) < n:
#         try:
#             tab.append(pobierz_int(input(f"Liczba {len(tab)+1}: ")))
#         except (NieLiczba, NieCalkowita) as e:
#             print("Błąd:", e)

#     print("Tablica:", tab)
# except BrakDanych as e:
#     print("Błąd:", e)

#6.31

from random import randint

roznica = lambda a , b: abs(a - b)

n = randint(10, 19)
wyniki = []

for _ in range(n):
    a = randint(-20, 20)
    b = randint(-20, 20)
    wartosc_roznicy = roznica(a, b)
    wyniki.append((a, b, wartosc_roznicy))
print(wyniki)

liczby_nieparzyste = []

def nieparzysta(N):
    for i in range(1, N + 1, 2):
        yield i

N = 20
m =  7

generator = nieparzysta(N)
for _ in range(m):
    liczby_nieparzyste.append(next(generator))
print(liczby_nieparzyste)