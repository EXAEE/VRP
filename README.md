# V Rzeczpospolita — Konstytucja

Otwarty, obywatelski projekt nowej Konstytucji Rzeczypospolitej Polskiej wraz z **mapą całego obowiązującego prawa** i narzędziami do zgłaszania zmian.

> **Status: wersja 0.2 (w toku).** Nic tu nie jest ustalone. Ten projekt nie ma
> zaplecza politycznego, nie reprezentuje żadnej partii i nie został przez nikogo przyjęty.
> To punkt wyjścia do rozmowy, nie jej podsumowanie.

---

## Co tu jest

| Plik | Co zawiera |
|---|---|
| [**KONSTYTUCJA.md**](KONSTYTUCJA.md) | Draft konstytucji. 13 rozdziałów, każdy artykuł oznaczony względem tekstu z 1997 r. |
| [**REJESTR-PROBLEMOW.md**](REJESTR-PROBLEMOW.md) | 17 policzalnych patologii obecnego prawa — z liczbami, źródłami i wskazaniem przepisu, który je naprawia |
| [**UZASADNIENIE.md**](UZASADNIENIE.md) | Dlaczego każda zmiana wygląda tak, a nie inaczej. Także: co jest sporne i jakie są warianty |
| [**KOLEJKA-ZMIAN.md**](KOLEJKA-ZMIAN.md) | Bufor roboczy — 15 zgłoszeń z pełną analizą, wariantami i kontrargumentami |
| [**prawo/MAPA-PRAWA.md**](prawo/MAPA-PRAWA.md) | Wykaz **wszystkich 3 647 obowiązujących ustaw** z linkami do ISAP i tekstów urzędowych |
| [**CONTRIBUTING.md**](CONTRIBUTING.md) | Jak zgłosić zmianę — krok po kroku, także jeśli nie jesteś prawnikiem ani nie znasz gita |
| [**GOVERNANCE.md**](GOVERNANCE.md) | Jak zapadają decyzje. Kto rozstrzyga spór i na jakiej podstawie |
| [**szablony/**](szablony) | Gotowe wzory: propozycja zmiany, ocena skutków regulacji, zgłoszenie sprzeczności w prawie |
| [**tools/**](tools) | Skrypty pobierające i przetwarzające dane z API Sejmu |

---

## Skala problemu w jednej tabeli

Dane pobrane maszynowo z [API ELI Kancelarii Sejmu](https://api.sejm.gov.pl/eli), stan sierpień 2026:

| | |
|---|---:|
| Pozycji ogłoszonych w Dzienniku Ustaw od 1918 r. | **97 667** |
| Aktów pozostających w mocy | **20 446** |
| Obowiązujących ustaw | **3 647** |
| → z tego ustaw merytorycznych | **1 170** |
| → z tego **samych nowelizacji** | **2 477** |
| Obowiązujących rozporządzeń | **10 982** |
| Ustaw merytorycznych sprzed 1990 r. wciąż w mocy | **128** |

**Na jedną ustawę merytoryczną przypada 2,1 obowiązującej ustawy nowelizującej.**
Prawa się w Polsce nie pisze — dokleja się je do istniejącego, aż przestaje być czytelne.

Sprawdź sam:
```bash
python3 tools/pobierz_ustawy.py    # ~2 min
python3 tools/generuj_mape.py
```

---

## Główne założenia draftu

Wariant **„naprawa 1997"** — zostaje ustrój parlamentarno-gabinetowy, dochodzą twarde bezpieczniki:

1. **Instytucje odporne na przechwycenie.** Trybunał Konstytucyjny wybierany większością 3/5, z rotacją 1/3 składu co 3 lata i kadencją 9 lat bez reelekcji. Jedna większość parlamentarna nie obsadzi trybunału.
2. **KRS wraca do sędziów.** 15 sędziowskich członków wybieranych przez sędziów, w wyborach bezpośrednich, z konstytucyjnie zagwarantowaną większością w Radzie.
3. **Prokuratura odcięta od polityki.** Konstytucjonalizacja, bezwzględny zakaz łączenia funkcji Prokuratora Generalnego z jakąkolwiek funkcją polityczną, zakaz poleceń w sprawach indywidualnych.
4. **Koniec „prerogatywy jako blokady".** Twarde terminy na powołanie sędziego (30 dni) i przyjęcie ślubowania (7 dni). Bezskuteczny upływ = skutek następuje z mocy prawa.
5. **Publikacja z mocy prawa.** Wyrok TK i każdy akt normatywny ogłasza się w 3 dni, bez czyjejkolwiek zgody. Nieogłoszony w terminie uważa się za ogłoszony.
6. **Konstytucyjna dyscyplina legislacyjna** — nowy rozdział III: minimalne vacatio legis, zakaz wrzutek, zakaz ustaw zbiorczych, obowiązkowe teksty ujednolicone, ślad legislacyjny, przegląd każdej ustawy co 10 lat, bilans obciążeń regulacyjnych.
7. **Nowe prawo: prawo do zrozumiałego prawa** (art. 61a). Nikt nie musi kupować dostępu do treści prawa, które go wiąże.
8. **Organ wyborczy w Konstytucji** (art. 101a) — dziś PKW nie jest w niej wymieniona ani razu, więc zwykła większość może przebudować organ, który liczy jej głosy. Plus zakaz zmiany ordynacji na 6 miesięcy przed wyborami (art. 100a).
9. **Minimum egzystencjalne** (art. 30a) — woda, jedzenie, schronienie i pomoc medyczna dla każdego pod władzą RP, niezależnie od papierów.
10. **Systemy zautomatyzowane** (art. 94k–94n) — żadne rozstrzygnięcie o prawach człowieka wyłącznie przez maszynę, zakaz cichej podmiany systemu, tajemnica dostawcy nie zasłania uzasadnienia.

Pełne uzasadnienie: [UZASADNIENIE.md](UZASADNIENIE.md).

---

## Czego ten projekt nie robi

Uczciwie, żeby nie było nieporozumień:

- **Rozstrzyga jeden spór światopoglądowy — art. 18 — i mówi o tym wprost.** Usunięcie określeń płci otwiera małżeństwo dla par jednopłciowych i nie jest przedstawiane jako zmiana językowa. Poza tym jednym wyjątkiem draft sporów nie rozstrzyga: [aborcja](KOLEJKA-ZMIAN.md#z-05--prawo-do-aborcji) pozostaje opisana wariantami, bez wyboru.
- **Nie ma rozwiązania problemu neosędziów.** Art. 239 jest szkicem i punktem otwartym. Każdy wariant ma poważny koszt — opisane w uzasadnieniu.
- **Nie jest kompletny.** Artykuły przeniesione z 1997 r. bez zmian są oznaczone zbiorczo, nie rozpisane. To zadanie na 0.3.
- **Nie ma zaplecza prawniczego.** Draft powstał jako punkt wyjścia. Wymaga przejrzenia przez konstytucjonalistów, legislatorów i praktyków. Jeśli nim jesteś — [tędy](CONTRIBUTING.md).

---

## Jak się włączyć

Nie musisz umieć gita ani być prawnikiem.

| Chcę… | Zrób to |
|---|---|
| zaproponować zmianę artykułu | [otwórz issue „Propozycja zmiany"](../../issues/new?template=propozycja-zmiany.yml) |
| zgłosić patologię obecnego prawa | [issue „Problem prawa"](../../issues/new?template=problem-prawa.yml) |
| wskazać sprzeczność między ustawami | [issue „Sprzeczność w prawie"](../../issues/new?template=sprzecznosc.yml) |
| poprawić błąd w mapie prawa | [issue „Błąd w mapie"](../../issues/new?template=blad-mapy.yml) |
| po prostu podyskutować | [Discussions](../../discussions) |
| wnieść gotowy tekst | [pull request](CONTRIBUTING.md#pull-requesty) |

Zasady dyskusji, kryteria oceny propozycji i sposób rozstrzygania sporów: [GOVERNANCE.md](GOVERNANCE.md).

---

## Źródła danych

- [API ELI Kancelarii Sejmu](https://api.sejm.gov.pl/eli) — zasób i status wszystkich aktów Dz.U.
- [ISAP](https://isap.sejm.gov.pl) — teksty aktów prawnych
- [Konstytucja RP z 2 kwietnia 1997 r.](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970780483) — Dz.U. 1997 nr 78 poz. 483
- Grant Thornton, [Barometr Prawa](https://grantthornton.pl/publikacja/barometr-prawa-edycja-11/) — jakość legislacji

## Licencja

Treść: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pl). Kod w `tools/`: MIT.
Korzystaj, przerabiaj, spieraj się.
