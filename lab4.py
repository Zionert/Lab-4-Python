import sys

def czytaj_linie(nazwa_pliku):
    with open(nazwa_pliku, 'r', encoding='utf-8') as f:
        for linia in f:
            yield linia.strip()

def filtruj_logi(gen, poziom):
    for linia in gen:
        if poziom in linia:
            yield linia

gen = filtruj_logi(czytaj_linie("log.txt"), "ERROR")

def licz_statystyki(gen):
    stat = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for linia in gen:
        for klucz in stat:
            if klucz in linia:
                 stat[klucz] += 1
                 yield stat

print("Funkcja czytaj_linie:")

for linia in czytaj_linie("log.txt"):
    print(linia)

print("Funkcja filtruj_logi:")

for linia in filtruj_logi(czytaj_linie("log.txt"), "ERROR"):
    print(linia)

print("Funkcja licz_statystyk:")

for stat in licz_statystyki(czytaj_linie("log.txt")):
    print(stat)

print("Porównanie z listą składaną")

linie = [linia.strip() for linia in open("log.txt", encoding="utf-8")]
print("Lista:", sys.getsizeof(linie))

gen = czytaj_linie("log.txt")
print("Generator:", sys.getsizeof(gen))
