# Mapa polskiego prawa

Kompletny, generowany maszynowo wykaz **wszystkich ustaw pozostających w mocy** wraz z odnośnikami do ISAP i do tekstów urzędowych.

> Nie edytuj plików w tym katalogu ręcznie. Powstają ze skryptów `tools/pobierz_ustawy.py` i `tools/generuj_mape.py`, odpytujących [API ELI Kancelarii Sejmu](https://api.sejm.gov.pl/eli).

**Stan danych:** 97667 pozycji Dziennika Ustaw z lat 1918–2026.

## Skala problemu w liczbach

| Wielkość | Liczba |
|---|---|
| Wszystkie pozycje ogłoszone w Dz.U. od 1918 r. | **97 667** |
| Akty pozostające w mocy (wszystkie rodzaje) | **20 446** |
| Ustawy pozostające w mocy | **3 647** |
| → w tym ustawy merytoryczne | **1 170** |
| → w tym same ustawy nowelizujące | **2 477** |
| Rozporządzenia pozostające w mocy | **10 982** |

Na każdą ustawę merytoryczną przypada średnio **2.1** obowiązującej ustawy nowelizującej. Ten jeden wskaźnik streszcza chorobę polskiej legislacji: prawa nie pisze się od nowa, tylko dokleja do istniejącego, aż przestaje być czytelne dla kogokolwiek.

## Punkt wyjścia — obowiązująca Konstytucja

| Akt | Publikator | ISAP |
|---|---|---|
| Konstytucja Rzeczypospolitej Polskiej z dnia 2 kwietnia 1997 r. | Dz.U. 1997 nr 78 poz. 483 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970780483) |

## Kodeksy

| Kodeks | Publikator | ISAP |
|---|---|---|
| Kodeks cywilny | Dz.U. 1964 nr 16 poz. 93 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093) |
| Kodeks postępowania cywilnego | Dz.U. 1964 nr 43 poz. 296 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640430296) |
| Kodeks karny | Dz.U. 1997 nr 88 poz. 553 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970880553) |
| Kodeks postępowania karnego | Dz.U. 1997 nr 89 poz. 555 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970890555) |
| Kodeks karny wykonawczy | Dz.U. 1997 nr 90 poz. 557 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970900557) |
| Kodeks wykroczeń | Dz.U. 1971 nr 12 poz. 114 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19710120114) |
| Kodeks postępowania w sprawach o wykroczenia | Dz.U. 2001 nr 106 poz. 1148 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20011061148) |
| Kodeks karny skarbowy | Dz.U. 1999 nr 83 poz. 930 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19990830930) |
| Kodeks pracy | Dz.U. 1974 nr 24 poz. 141 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19740240141) |
| Kodeks rodzinny i opiekuńczy | Dz.U. 1964 nr 9 poz. 59 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640090059) |
| Kodeks spółek handlowych | Dz.U. 2000 nr 94 poz. 1037 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20000941037) |
| Kodeks postępowania administracyjnego | Dz.U. 1960 nr 30 poz. 168 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19600300168) |
| Kodeks wyborczy | Dz.U. 2011 nr 21 poz. 112 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20110210112) |
| Kodeks morski | Dz.U. 2001 nr 138 poz. 1545 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20011381545) |
| Ordynacja podatkowa | Dz.U. 1997 nr 137 poz. 926 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19971370926) |
| Prawo o postępowaniu przed sądami administracyjnymi | Dz.U. 2002 nr 153 poz. 1270 | [ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20021531270) |

## Dziedziny

| Dziedzina | Ustawy merytoryczne | Nowelizacje |
|---|---:|---:|
| [Pozostałe / niesklasyfikowane](dziedziny/inne.md) | 252 | 184 |
| [Podatki, finanse publiczne, rynek finansowy](dziedziny/finanse.md) | 117 | 496 |
| [Środowisko, rolnictwo, gospodarka wodna](dziedziny/srodowisko.md) | 82 | 179 |
| [Ustawy epizodyczne, okolicznościowe i jednostkowe](dziedziny/epizodyczne.md) | 80 | 16 |
| [Prawo pracy i zabezpieczenie społeczne](dziedziny/praca.md) | 75 | 185 |
| [Budownictwo, transport, gospodarka przestrzenna](dziedziny/infrastruktura.md) | 69 | 190 |
| [Działalność gospodarcza, spółki, rynek](dziedziny/gospodarka.md) | 62 | 135 |
| [Obronność, bezpieczeństwo, służby](dziedziny/bezpieczenstwo.md) | 53 | 88 |
| [Ochrona zdrowia](dziedziny/zdrowie.md) | 51 | 106 |
| [Samorząd terytorialny i administracja publiczna](dziedziny/samorzad.md) | 46 | 107 |
| [Kultura, dziedzictwo, sport, wyznania](dziedziny/kultura.md) | 38 | 25 |
| [Oświata, szkolnictwo wyższe, nauka](dziedziny/edukacja.md) | 38 | 77 |
| [Umowy międzynarodowe i Unia Europejska](dziedziny/miedzynarodowe.md) | 34 | 22 |
| [Prawo karne, wykroczenia, wykonawcze](dziedziny/karne.md) | 33 | 130 |
| [Prawo cywilne, rodzinne, spadkowe, mieszkaniowe](dziedziny/cywilne.md) | 27 | 107 |
| [Sądy, trybunały, prokuratura, zawody prawnicze](dziedziny/sady.md) | 27 | 120 |
| [Ustrój państwa i prawo konstytucyjne](dziedziny/ustroj.md) | 26 | 163 |
| [Energetyka i surowce](dziedziny/energetyka.md) | 25 | 71 |
| [Prawa człowieka, cudzoziemcy, równe traktowanie](dziedziny/prawa-czlowieka.md) | 19 | 41 |
| [Cyfryzacja, media, telekomunikacja, dane](dziedziny/cyfryzacja.md) | 16 | 35 |

## Pliki

- [`ustawy.csv`](ustawy.csv) — pełna tabela wszystkich obowiązujących ustaw (ELI, publikator, tytuł, dziedzina, linki). Do arkusza, do skryptu, do czego chcesz.
- [`statystyki.json`](statystyki.json) — liczby użyte w [rejestrze problemów](../REJESTR-PROBLEMOW.md).
- [`dziedziny/`](dziedziny) — wykazy tematyczne.

## Jak odświeżyć

```bash
python3 tools/pobierz_ustawy.py   # pobiera Dz.U. 1918-dziś (~2 min)
python3 tools/generuj_mape.py     # przelicza mapę i statystyki
```

## Zastrzeżenie

Klasyfikacja do dziedzin jest heurystyczna — opiera się na wzorcach w tytule aktu. Akt trafiający do złej szuflady to **błąd do zgłoszenia**: otwórz issue z etykietą `mapa-prawa` albo popraw wzorzec w `tools/generuj_mape.py`. Statusy pochodzą z ISAP i bywają opóźnione względem stanu faktycznego.
