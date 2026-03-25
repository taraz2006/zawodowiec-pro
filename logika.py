import json
from datetime import datetime

def oblicz_dni(data_docelowa):
    """Oblicza ile dni zostało od dzisiaj do podanej daty."""
    dzisiaj = datetime.now()
    roznica = data_docelowa - dzisiaj
    if roznica.days < 0:
        return 0
    return roznica.days

def wczytaj_baze(sciezka="baza_pytan.json"):
    """Wczytuje pytania i rozwiązania z pliku JSON."""
    try:
        with open(sciezka, 'r', encoding='utf-8') as plik:
            dane = json.load(plik)
            return dane
    except FileNotFoundError:
        return [] # Zwraca pustą listę, jeśli plik jeszcze nie istnieje
