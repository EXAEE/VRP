# Prawo czterech państw w liczbach

Zestawienie zasobu prawa Polski, Ukrainy, Białorusi i Mołdawii — z tych samych
pytań, ale **nie z tych samych danych**, bo cztery państwa liczą swoje prawo
czterema różnymi metodami.

Surowe dane: [`statystyki.json`](../prawo/statystyki.json) (PL), [`statystyki-ua.json`](../prawo/statystyki-ua.json),
[`statystyki-by.json`](../prawo/statystyki-by.json), [`statystyki-md.json`](../prawo/statystyki-md.json).
Każdy plik zawiera osobną sekcję `zastrzezenia` i `brak_danych`.

---

## Zanim spojrzysz na tabelę

**Te liczby nie są wprost porównywalne i nikt nie powinien udawać, że są.**
To nie jest zastrzeżenie na wszelki wypadek — to jest główny wniosek z tego
zestawienia.

| Państwo | Co właściwie liczy rejestr |
|---|---|
| **Polska** | Pełna kwalifikacja: każdy akt ma ustalony status „w mocy / uchylony". API ELI Kancelarii Sejmu podaje to wprost. |
| **Ukraina** | Status ma tylko część bazy. **43% rekordów (125 852) ma stan „nieokreślony".** Liczba „w mocy" to więc dolna granica, nie wynik. |
| **Białoruś** | Rejestr **w ogóle nie publikuje** liczby aktów w mocy. Dostępne są liczby dokumentów w bankach danych — razem z uchylonymi. |
| **Mołdawia** | Rejestr **nie zna kategorii „w mocy"**. Filtr statusu jest niesprawny: zapytanie o akty uchylone zwraca ten sam wynik co zapytanie bez filtru. |

Trzy z czterech państw nie potrafią odpowiedzieć na pytanie „ile prawa u nas
obowiązuje". To samo w sobie jest faktem o stanie tych systemów prawnych —
i pierwszym argumentem za tym, o czym mówi [`../PROBLEM-REGISTER.md`](../PROBLEM-REGISTER.md):
**prawa, którego nie da się policzyć, nie da się też poznać.**

---

## Co da się porównać

Trzy rzeczy wytrzymują zestawienie, bo znaczą wszędzie to samo.

### Ustawy w mocy

| Państwo | Ustawy w mocy | Źródło |
|---|---:|---|
| Polska | **3 647** (w tym 1 170 merytorycznych i 2 477 nowelizujących) | API ELI |
| Ukraina | **6 806** | zakon.rada.gov.ua |
| Białoruś | brak danych *(2 488 kodeksów i ustaw **zarejestrowanych** od 1999 r., stan na 29.12.2018)* | pravo.by |
| Mołdawia | brak danych *(6 622 ustawy **w rejestrze od 1989 r.**, z czego 321 oznaczono jako uchylone — znacznik niekompletny)* | legis.md |

Polska jest jedynym z czterech państw, które rozdziela ustawy **merytoryczne**
od **nowelizujących**. To rozróżnienie jest tu kluczowe: z 3 647 obowiązujących
polskich ustaw **dwie trzecie to ustawy, które tylko zmieniają inne ustawy**.
Żaden z trzech pozostałych rejestrów nie pozwala nawet zadać tego pytania.

### Kodeksy w mocy

| Państwo | Kodeksy | Uwaga |
|---|---:|---|
| Polska | — | prawo polskie nie prowadzi odrębnej kategorii „kodeks" w rejestrze |
| Ukraina | **24** „Кодекс України" + 49 pozostałych kodeksów | podane wprost przez rejestr |
| Białoruś | **26** | wyliczone z listy „Действующие кодексы" |
| Mołdawia | brak danych *(43 pozycje w rejestrze, w tym kodeksy sowieckie i tytuły Kodeksu podatkowego liczone osobno)* | — |

### Konstytucja: wiek i liczba zmian

| Państwo | Uchwalona | Zmian | Ostatnia zmiana |
|---|---|---:|---|
| Polska | 2 kwietnia 1997 | 2 | 2009 |
| Ukraina | 28 czerwca 1996 | **9 redakcji** | obowiązuje od 1.01.2020 |
| Białoruś | 15 marca 1994 | **3 referenda** (1996, 2004, 2022) | 2022 |
| Mołdawia | 29 lipca 1994 | **16 aktów zmieniających** (14 ustaw + 2 orzeczenia TK), 13 redakcji | 2024 |

Polska konstytucja jest **najmłodsza i najrzadziej zmieniana** z czterech.
Projekt V Rzeczypospolitej twierdzi, że to nie jest zaleta sama w sobie:
konstytucja z 1997 r. nie zawiodła dlatego, że jej zasady były złe, tylko
dlatego, że **założyła dobrą wolę** aktorów zamiast zapisać terminy i skutki.
Argumentacja: [`../RATIONALE.md`](../RATIONALE.md).

---

## Strumień nowego prawa

Tu porównanie jest jeszcze słabsze, bo każde państwo publikuje co innego
i w innym miejscu. Podajemy liczby razem z tym, CZEGO dotyczą.

| Państwo | 2024 | 2025 | Co to liczy |
|---|---:|---:|---|
| Polska | 1 984 | 1 900 | pozycje Dziennika Ustaw (ustawy + rozporządzenia + akty urzędowe) |
| Ukraina | 7 611 | 7 931 | **wszystkie** dokumenty w bazie ВРУ, wszystkich wydawców i rang |
| Ukraina — same ustawy | 226 | 188 | typ „Закон" w rejestrze |
| Białoruś | brak danych | brak danych | rejestr nie publikuje agregatów rocznych |
| Białoruś — ustawy sesyjnie | 31 *(sesja I 2024)* | 64 *(sesja II 2024–2025)* | **okresy sesyjne, nie lata** |
| Mołdawia | 2 874 | 2 830 | pozycje Monitorul Oficial, części I–III |

**Dwie pułapki w tej tabeli.** Ukraińskie 7 611 nie jest sześciokrotnością
polskiego 1 984 — to inna jednostka: dokumenty wszystkich organów w jednej
bazie kontra pozycje jednego promulgatora. Mołdawskie 2 874 obejmuje część III
Monitorul Oficial, czyli akty resortowe, które w Polsce trafiają do Monitora
Polskiego i dzienników urzędowych ministrów, a nie do Dziennika Ustaw.

---

## Dostępność danych — osobny wynik tego zestawienia

To, jak trudno było te liczby zdobyć, mówi o państwach więcej niż same liczby.

| Państwo | Publiczne API | Strona statystyk | Dostęp z zagranicy |
|---|---|---|---|
| Polska | **tak** — [API ELI](https://api.sejm.gov.pl/eli), otwarte, udokumentowane | tak | bez przeszkód |
| Ukraina | dane otwarte na [data.rada.gov.ua](https://data.rada.gov.ua) | **tak** — rejestr ma własne strony statystyczne | bez przeszkód |
| Białoruś | **nie** | **nie** | **zablokowany** — pravo.by oddaje HTTP 403, etalonline.by nie odpowiada |
| Mołdawia | **nie** (tylko niestabilne, sesyjne końcówki AJAX) | **nie** — jedyny licznik to wynik konkretnego zapytania | za Cloudflare; pełne PDF-y Monitorul Oficial **płatne** (wysokości opłaty nie potwierdza żaden z plików danych) |

Białoruskie liczby w tym zestawieniu pochodzą z **archiwum internetowego**
i z urzędowych PDF-ów parlamentu, bo rejestru nie da się odczytać z zewnątrz.
Mołdawskie — z licznika wyszukiwarki, przez przeglądarkę, bo automatyczny
odczyt jest blokowany.

**Dwa z czterech państw utrudniają policzenie własnego prawa.** Jedno z nich
dodatkowo bierze pieniądze za dostęp do urzędowego dziennika.

---

## Czego to zestawienie NIE mówi

- **Nie mówi, w którym państwie jest „za dużo prawa".** Sama liczba aktów nie
  jest miarą jakości ani nadmiaru — ustawa o dwóch artykułach liczy się tak
  samo jak kodeks.
- **Nie porównuje treści.** To zestawienie zasobu, nie oceny rozwiązań.
- **Nie obejmuje aktów prawa miejscowego** poza tym, co same rejestry włączają
  do swoich liczników. Białoruś prowadzi osobny bank aktów organów lokalnych;
  Polska, Ukraina i Mołdawia liczą je inaczej albo wcale. Wcześniejsza wersja tej
  sekcji podawała liczbę aktów w tym banku, której nie potwierdza żaden z plików
  danych poniżej — liczba została usunięta, a nie zostawiona.
- **Nie jest aktualne dłużej niż do następnego odczytu.** Pole `stan_na` mają
  trzy z czterech plików JSON, wszystkie 2026-09-17. Plik polski go nie ma —
  jego liczby odczytano z API ELI Kancelarii Sejmu w sierpniu 2026 r., a brak
  tego pola jest luką w danych, nie decyzją.
- **Wiersz o konstytucji Białorusi podważa jego własne źródło.** Tekst urzędowy
  wymienia trzy referenda; baza ЭТАЛОН nie wyodrębnia redakcji z 1996 r., za to
  wykazuje ustawę nowelizującą z 2021 r., której nie wymienia żaden nagłówek.
  W tabeli stoi liczba urzędowa; rozbieżność zapisano w polu `rozbieznosc`
  pliku `statystyki-by.json`.

---

*Stan na 17 września 2026 r. Metodologia i zastrzeżenia do każdej liczby —
w plikach JSON obok tego dokumentu.*
