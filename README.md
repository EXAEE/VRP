# V Rzeczpospolita — Konstytucja

Otwarty, obywatelski projekt nowej Konstytucji Rzeczypospolitej Polskiej wraz z **mapą całego obowiązującego prawa** i narzędziami do zgłaszania zmian.

> **Status: wersja 0.1, pierwszy draft.** Nic tu nie jest ustalone. Ten projekt nie ma
> zaplecza politycznego, nie reprezentuje żadnej partii i nie został przez nikogo przyjęty.
> To punkt wyjścia do rozmowy, nie jej podsumowanie.

---

## 🌍 Tłumaczenia — Переклади · Пераклады · Traduceri

Cały projekt (bez wykazu polskiego prawa) jest dostępny w trzech językach:

| Język | Katalog | Konstytucja | Uzasadnienie | Rejestr problemów |
|---|---|---|---|---|
| 🇺🇦 **Українська** | [`uk/`](uk/) | [Конституція](uk/KONSTYTUCJA.md) | [Обґрунтування](uk/UZASADNIENIE.md) | [Реєстр проблем](uk/REJESTR-PROBLEMOW.md) |
| 🇧🇾 **Беларуская** | [`be/`](be/) | [Канстытуцыя](be/KONSTYTUCJA.md) | [Абґрунтаванне](be/UZASADNIENIE.md) | [Рэестр праблем](be/REJESTR-PROBLEMOW.md) |
| 🇲🇩 **Română (MD)** | [`ro-MD/`](ro-MD/) | [Constituția](ro-MD/KONSTYTUCJA.md) | [Justificarea](ro-MD/UZASADNIENIE.md) | [Registrul problemelor](ro-MD/REJESTR-PROBLEMOW.md) |

W każdym katalogu są też `README.md`, `GOVERNANCE.md`, `CONTRIBUTING.md` i wszystkie
szablony zgłoszeń.

> **Wiążący jest wyłącznie tekst polski.** Tłumaczenia wykonano maszynowo, z pomocą
> modelu językowego, i **nie były weryfikowane przez tłumacza przysięgłego**.
> Każdy plik zaczyna się od takiej noty. Błędy w przekładzie zgłaszaj przez
> [issues](https://github.com/EXAEE/VRP/issues) — weryfikacja przez native speakerów
> jest potrzebna i mile widziana.

Dlaczego katalog nazywa się `ro-MD`, a nie „mołdawski": od 2023 r. językiem państwowym
Republiki Mołdawii jest — zgodnie z jej własną ustawą i orzeczeniem Trybunału
Konstytucyjnego — **limba română**. Szczegóły i sygnatury: [`VCWROEU.md`](VCWROEU.md).

### Prawo czterech państw w liczbach

[`prawo/POROWNANIE.md`](prawo/POROWNANIE.md) zestawia zasób prawa Polski, Ukrainy,
Białorusi i Mołdawii. Główny wniosek nie jest taki, jakiego się spodziewaliśmy:
**trzy z czterech rejestrów nie potrafią odpowiedzieć, ile prawa u nich obowiązuje**,
a dwa utrudniają policzenie tego z zewnątrz. Surowe dane: `prawo/statystyki-*.json`.

Kontekst tej gałęzi — razem z listą tego, co stoi na przeszkodzie idei, która ją
zamówiła: [**VCWROEU.md**](VCWROEU.md).

---

## 🏛️ V Rzeczpospolita Wspólna — jedna konstytucja czterech państw

Osobny dokument, **projekt 0.2**: konstytucje Polski, Ukrainy, Białorusi i Mołdawii
oraz projekt obywatelski z tego repozytorium **złączone w jeden tekst** federacji
parlamentarnej. 240 artykułów w 14 tytułach, przy każdym znacznik źródła.

| | |
|---|---|
| **Katalog** | [`commonwealth/`](commonwealth/) |
| **Tekst wiążący** | [angielski](commonwealth/CONSTITUTION.md) — tak stanowi art. 240 ust. 5 samego projektu |
| **Uzasadnienie** | [RATIONALE.md](commonwealth/RATIONALE.md) |
| **Wady wciąż otwarte** | [DEFECTS.md](commonwealth/DEFECTS.md) |
| **Tłumaczenia** | [🇵🇱](commonwealth/pl/CONSTITUTION.md) · [🇺🇦](commonwealth/uk/CONSTITUTION.md) · [🇧🇾](commonwealth/be/CONSTITUTION.md) · [🇲🇩](commonwealth/ro-MD/CONSTITUTION.md) |

**To nie jest nowa wersja polskiego draftu.** [`KONSTYTUCJA.md`](KONSTYTUCJA.md)
pozostaje tym, czym była — projektem konstytucji **dla Polski**, w wersji 0.1.
Jest jednym z pięciu źródeł tamtego tekstu i nie zostaje przez niego zastąpiona.
Numer 0.2 znaczy „drugi artefakt w tej linii pracy", a nie „następca".

Z Białorusi wzięto **wyłącznie procedurę** — obowiązkowe pytanie sądu do Trybunału,
kontrolę prewencyjną przed podpisem, prawo zwracania się do organów we własnym języku.
Ideologia państwowa, kara śmierci, immunitet byłego prezydenta i organ ponad parlamentem
zostały **wymienione z nazwy jako wykluczone** (art. 225 ust. 2 i RATIONALE.md).
Przemilczenie byłoby tu nieuczciwe.

Projekt **sam wypisuje w art. 239 cztery przeszkody, których żadnym sformułowaniem
nie da się usunąć**: mołdawską neutralność z art. 11 ust. 2, ustawę 344/1994 o Gagauzji,
ukraiński art. 157 ust. 2 (zakaz zmiany konstytucji w stanie wojennym) i białoruskie
przepisy, które musiałyby najpierw zniknąć.

> **Najcięższa wada draftu 0.2 — znaleziona przez tłumaczy, nie przez autorkę:**
> art. 56 daje każdemu prawo zwrócenia się do Komisarza Praw, którego żaden tytuł
> tej konstytucji nie powołuje. Pełna lista: [DEFECTS.md](commonwealth/DEFECTS.md).

---

## Co tu jest

| Plik | Co zawiera |
|---|---|
| [**KONSTYTUCJA.md**](KONSTYTUCJA.md) | Draft konstytucji. 13 rozdziałów, każdy artykuł oznaczony względem tekstu z 1997 r. |
| [**REJESTR-PROBLEMOW.md**](REJESTR-PROBLEMOW.md) | 17 policzalnych patologii obecnego prawa — z liczbami, źródłami i wskazaniem przepisu, który je naprawia |
| [**UZASADNIENIE.md**](UZASADNIENIE.md) | Dlaczego każda zmiana wygląda tak, a nie inaczej. Także: co jest sporne i jakie są warianty |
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

## Główne założenia draftu 0.1

Wariant **„naprawa 1997"** — zostaje ustrój parlamentarno-gabinetowy, dochodzą twarde bezpieczniki:

1. **Instytucje odporne na przechwycenie.** Trybunał Konstytucyjny wybierany większością 3/5, z rotacją 1/3 składu co 3 lata i kadencją 9 lat bez reelekcji. Jedna większość parlamentarna nie obsadzi trybunału.
2. **KRS wraca do sędziów.** 15 sędziowskich członków wybieranych przez sędziów, w wyborach bezpośrednich, z konstytucyjnie zagwarantowaną większością w Radzie.
3. **Prokuratura odcięta od polityki.** Konstytucjonalizacja, bezwzględny zakaz łączenia funkcji Prokuratora Generalnego z jakąkolwiek funkcją polityczną, zakaz poleceń w sprawach indywidualnych.
4. **Koniec „prerogatywy jako blokady".** Twarde terminy na powołanie sędziego (30 dni) i przyjęcie ślubowania (7 dni). Bezskuteczny upływ = skutek następuje z mocy prawa.
5. **Publikacja z mocy prawa.** Wyrok TK i każdy akt normatywny ogłasza się w 3 dni, bez czyjejkolwiek zgody. Nieogłoszony w terminie uważa się za ogłoszony.
6. **Konstytucyjna dyscyplina legislacyjna** — nowy rozdział III: minimalne vacatio legis, zakaz wrzutek, zakaz ustaw zbiorczych, obowiązkowe teksty ujednolicone, ślad legislacyjny, przegląd każdej ustawy co 10 lat, bilans obciążeń regulacyjnych.
7. **Nowe prawo: prawo do zrozumiałego prawa** (art. 61a). Nikt nie musi kupować dostępu do treści prawa, które go wiąże.

Pełne uzasadnienie: [UZASADNIENIE.md](UZASADNIENIE.md).

---

## Czego ten projekt nie robi

Uczciwie, żeby nie było nieporozumień:

- **Nie rozstrzyga sporów światopoglądowych.** Art. 18 przeniesiony bez zmian nie dlatego, że to rozstrzygnięcie, tylko dlatego, że draft nie ma mandatu, żeby rozstrzygać za uczestników. Warianty są opisane, wybór należy do dyskusji.
- **Nie ma rozwiązania problemu neosędziów.** Art. 239 jest szkicem i punktem otwartym. Każdy wariant ma poważny koszt — opisane w uzasadnieniu.
- **Nie jest kompletny.** Artykuły przeniesione bez zmian są w wersji 0.1 oznaczone zbiorczo, nie rozpisane. To zadanie na 0.2.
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
