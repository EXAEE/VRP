# Rejestr problemów polskiego prawa

> **TŁUMACZENIE NIEOFICJALNE, INFORMACYJNE. Moc wiążącą ma tekst angielski**
> ([`PROBLEM-REGISTER.md`](../PROBLEM-REGISTER.md)). W razie jakiejkolwiek rozbieżności rozstrzyga tekst angielski.
> Tłumaczenie wykonano maszynowo, z pomocą modelu językowego, i **nie sprawdził go
> tłumacz przysięgły**. Wersje polska, ukraińska, białoruska i rumuńska mają ten sam
> status: wszystkie są tłumaczeniami.
>
> Błąd w tłumaczeniu? Otwórz issue: <https://github.com/EXAEE/VRP/issues>

Diagnoza, z której wynika projekt konstytucji. Każdy problem opisany tak samo:
**co jest zepsute → dowód liczbowy albo źródłowy → który przepis projektu ma to naprawić**.

Bez tej sekcji projekt byłby zbiorem opinii. Z nią — odpowiedzią na policzalne zjawiska.

> Liczby dotyczące zasobu prawa pochodzą z [API ELI Kancelarii Sejmu](https://api.sejm.gov.pl/eli),
> pobrane skryptem [`tools/pobierz_ustawy.py`](../tools/pobierz_ustawy.py) i policzone
> przez [`tools/generuj_mape.py`](../tools/generuj_mape.py). Stan: sierpień 2026.
> Surowe dane: [`prawo/statystyki.json`](../prawo/statystyki.json).
> **Każdą z nich możesz sprawdzić sam, odpalając te dwa skrypty.**

---

## Spis problemów

| # | Problem | Naprawia |
|---|---|---|
| [P-01](#p-01-inflacja-prawa) | Inflacja prawa | art. 94a, 94f, 94g |
| [P-02](#p-02-prawo-doklejane-nie-pisane) | Prawo doklejane, nie pisane | art. 94d, 94e |
| [P-03](#p-03-prawo-nie-do-znalezienia) | Prawo nie do znalezienia | art. 61a, 94e |
| [P-04](#p-04-vacatio-legis-jako-fikcja) | Vacatio legis jako fikcja | art. 94b |
| [P-05](#p-05-wrzutki) | Wrzutki legislacyjne | art. 94c |
| [P-06](#p-06-konsultacje-na-niby) | Konsultacje na niby | art. 94h, 94i |
| [P-07](#p-07-śmieci-w-systemie) | Śmieci w systemie | art. 94g, 241 |
| [P-08](#p-08-trybunał-konstytucyjny-do-przechwycenia) | TK do przechwycenia | art. 194, 195 |
| [P-09](#p-09-niepublikowanie-wyroków) | Niepublikowanie wyroków | art. 88, 190 |
| [P-10](#p-10-krs-pod-kontrolą-polityków) | KRS pod kontrolą polityków | art. 187 |
| [P-11](#p-11-prokuratura-zrośnięta-z-rządem) | Prokuratura zrośnięta z rządem | art. 215a–215c |
| [P-12](#p-12-prerogatywa-jako-narzędzie-blokady) | Prerogatywa jako blokada | art. 144 ust. 5–6 |
| [P-13](#p-13-prawo-łaski-bez-granic) | Prawo łaski bez granic | art. 139 |
| [P-14](#p-14-stan-nadzwyczajny-którego-nie-ma) | Stan nadzwyczajny, którego nie ma | art. 228 ust. 8, 234a |
| [P-15](#p-15-inwigilacja-bez-kontroli) | Inwigilacja bez kontroli | art. 49 |
| [P-16](#p-16-wydatki-poza-budżetem) | Wydatki poza budżetem | art. 216, 219 |
| [P-17](#p-17-brak-sankcji-za-delikt-konstytucyjny) | Brak sankcji za delikt konstytucyjny | art. 189a, 199–201 |

---

## P-01. Inflacja prawa

**Co jest zepsute.** Państwo produkuje więcej prawa, niż ktokolwiek jest w stanie przeczytać, a tym bardziej zastosować.

**Dowód.**

| Wskaźnik | Wartość |
|---|---|
| Pozycje ogłoszone w Dzienniku Ustaw od 1918 r. | **97 667** |
| Akty pozostające w mocy (wszystkie rodzaje) | **20 446** |
| Rozporządzenia pozostające w mocy | **10 982** |
| Pozycje Dz.U. w 2024 r. | **1 984** |
| Pozycje Dz.U. w 2025 r. | **1 900** |
| Rekordowy rocznik (2004) | **2 889** pozycji |

Wg [Barometru Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/) (Grant Thornton) w 2025 r. weszło w życie **12 470 stron** nowych aktów prawnych. To spadek o 12% r/r i o 64% wobec 2023 r. — i mimo tego spadku wciąż poziom, przy którym pełna lektura rocznej produkcji legislacyjnej jest fizycznie niewykonalna.

Ten sam raport: **na jedną uchyloną regulację przypada 25 nowych lub zmienionych przepisów**.

**Konstytucja z 1997 r.** nie zawiera ani jednego przepisu ograniczającego objętość ani tempo produkcji prawa.

**Naprawa.** [`art. 94a`](CONSTITUTION.md) (zasady stanowienia prawa, w tym stabilność i odwracalność) • [`art. 94f`](CONSTITUTION.md) (bilans obciążeń regulacyjnych — coroczne, jawne rozliczenie: ile weszło, ile wyszło, ile to kosztuje) • [`art. 94g`](CONSTITUTION.md) (obowiązkowy przegląd każdej ustawy raz na 10 lat).

---

## P-02. Prawo doklejane, nie pisane

**Co jest zepsute.** Ustaw się nie pisze — do istniejących dokleja się kolejne warstwy, aż tekst przestaje być czytelny bez komentarza.

**Dowód.**

| Wskaźnik | Wartość |
|---|---|
| Ustawy pozostające w mocy | **3 647** |
| → z tego ustawy merytoryczne | **1 170** |
| → z tego **same ustawy nowelizujące** | **2 477** |
| Stosunek | **2,1 nowelizacji na jedną ustawę merytoryczną** |

Dwie trzecie obowiązującego ustawodawstwa to akty, które same z siebie nic nie regulują — istnieją tylko po to, żeby zmieniać coś innego.

**Naprawa.** [`art. 94d`](CONSTITUTION.md) (zakaz ustaw zbiorczych bez wspólnego celu; odrębne głosowanie przy zmianie więcej niż pięciu ustaw; obowiązek dołączenia tekstu ujednoliconego do projektu) • [`art. 94e`](CONSTITUTION.md) (tekst ujednolicony w 14 dni od każdej zmiany, jako tekst urzędowy).

---

## P-03. Prawo nie do znalezienia

**Co jest zepsute.** Ustalenie, jaki przepis obowiązuje danego dnia w danym brzmieniu, wymaga płatnego systemu informacji prawnej albo prawnika. Obywatel ma obowiązek znać prawo, którego państwo nie udostępnia w używalnej formie.

**Dowód.** Tekst ujednolicony nie jest w Polsce obowiązkowy po każdej nowelizacji ani terminowy. Przy 2 477 obowiązujących ustawach nowelizujących oznacza to, że dla znacznej części ustaw aktualne brzmienie trzeba złożyć samodzielnie z kilku aktów.

**Naprawa.** [`art. 61a`](CONSTITUTION.md) (**prawo do zrozumiałego prawa** — nowe prawo konstytucyjne: nikt nie ma obowiązku kupować dostępu do treści prawa, które go wiąże; ochrona osoby, która zastosowała się do informacji udzielonej przez organ) • [`art. 94e`](CONSTITUTION.md).

---

## P-04. Vacatio legis jako fikcja

**Co jest zepsute.** Prawo wchodzi w życie zanim adresat zdąży się o nim dowiedzieć.

**Dowód** ([Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/)):

| Wskaźnik | Wartość |
|---|---|
| Średnie vacatio legis ustaw gospodarczych (2025) | **38 dni** |
| Ustawy wchodzące w życie natychmiast | **58%** |
| Rozporządzenia wchodzące w życie natychmiast | **52%** |

**Naprawa.** [`art. 94b`](CONSTITUTION.md): minimum **30 dni** dla każdej ustawy, **6 miesięcy** dla danin i nowych obowiązków przedsiębiorców, podatki roczne — od nowego roku. Skrócenie tylko przy zagrożeniu życia/zdrowia/bezpieczeństwa albo gdy ustawa wyłącznie znosi obowiązki, w odrębnym głosowaniu i z uzasadnieniem w tekście ustawy. Ustawa naruszająca te terminy **nie wywołuje skutków przed ich upływem**.

---

## P-05. Wrzutki

**Co jest zepsute.** Przepis niemający nic wspólnego z projektem trafia do ustawy jako „poprawka" w drugim czytaniu — z pominięciem pierwszego czytania, konsultacji, oceny skutków i uwagi opinii publicznej.

**Dowód.** Trybunał Konstytucyjny wielokrotnie uznawał tę praktykę za naruszenie trybu (linia orzecznicza o „zakresie przedmiotowym poprawki"), ale zakaz nie ma rangi konstytucyjnej i sankcji proceduralnej — Marszałek nie ma obowiązku odmówić poddania wrzutki pod głosowanie.

**Naprawa.** [`art. 94c`](CONSTITUTION.md): konstytucjonalizacja zakazu + obowiązek odmowy przez Marszałka + kontrola tej odmowy przez TK na wniosek 15 posłów + **przepis wprowadzony wrzutką jest niekonstytucyjny z powodu wady trybu, niezależnie od treści**.

---

## P-06. Konsultacje na niby

**Co jest zepsute.** Konsultacje publiczne są albo pomijane, albo prowadzone tak, że nie wpływają na treść.

**Dowód** ([Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/)):

| Wskaźnik | Wartość |
|---|---|
| Ustawy uchwalone „bajpasem", bez konsultacji | **14%** |
| Projekty bez dokumentacji konsultacji | **29%** |
| Projekty, w których rząd nie odniósł się do uwag ekspertów | **46%** |

Mechanizm bajpasu: projekt rządowy wnoszony jako poselski, żeby ominąć obowiązek konsultacji i oceny skutków regulacji.

**Naprawa.** [`art. 94h`](CONSTITUTION.md) (min. 30 dni konsultacji, jawność uwag od pierwszego dnia, obowiązek odniesienia się do każdej uwagi z podaniem przyczyny odrzucenia, naruszenie = wada trybu) • [`art. 94i`](CONSTITUTION.md) (**ślad legislacyjny**: kto napisał przepis, kto go zgłosił, imienny podpis pod poprawką, wszystko w danych otwartych).

---

## P-07. Śmieci w systemie

**Co jest zepsute.** W mocy pozostają ustawy pozbawione znaczenia normatywnego. Nikt ich nie uchyla, bo nikt nie jest za to odpowiedzialny.

**Dowód.** Wśród obowiązujących ustaw merytorycznych:

- **80 ustaw** to akty epizodyczne, okolicznościowe i jednostkowe — o nadaniu nazwy uczelni, o ustanowieniu dnia, o dokończeniu budowy jednego zbiornika wodnego, o szczególnych rozwiązaniach na czas jednej wizyty zagranicznej
- **128 ustaw merytorycznych sprzed 1990 r.** wciąż obowiązuje, w tym **115 z okresu PRL** i **13 z II RP**
- najstarsza obowiązująca: [ustawa z 1920 r. o nabywaniu nieruchomości przez cudzoziemców](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19200310178)
- wciąż w mocy m.in. [ustawa z 1932 r. o Funduszu Obrotowym Reformy Rolnej](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19320260236) i [ustawa z 1935 r. o pobieraniu odsetek od zaległości w podatkach państwowych](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19350220129)

Pełny wykaz: [`prawo/dziedziny/epizodyczne.md`](../prawo/dziedziny/epizodyczne.md).

**Uwaga uczciwościowa.** Wiek ustawy nie jest wadą — [ustawa z 1933 r. o grobach i cmentarzach wojennych](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19330390311) działa i nie ma powodu jej ruszać. Problem to **brak jakiegokolwiek mechanizmu przeglądu**: nikt nigdy nie sprawdza, czy akt jeszcze coś reguluje.

**Naprawa.** [`art. 94g`](CONSTITUTION.md) (obowiązkowe wygaśnięcie ustaw epizodycznych po max. 5 latach; przegląd każdej ustawy co 10 lat z publicznym wnioskiem: utrzymać / zmienić / uchylić) • [`art. 241`](CONSTITUTION.md) (jednorazowe posprzątanie: w 12 miesięcy projekt ustawy uchylającej akty bez znaczenia normatywnego, w 60 miesięcy przegląd całego zasobu).

---

## P-08. Trybunał Konstytucyjny do przechwycenia

**Co jest zepsute.** Cały skład TK wybiera jedna izba parlamentu zwykłą większością. Wystarczy jedna kadencja z większością sejmową, żeby obsadzić trybunał ludźmi jednej opcji — a potem nie ma organu, który mógłby to skorygować.

**Dowód.**

- **8 października 2015** — Sejm VII kadencji wybrał 5 sędziów, w tym 2 na stanowiska opróżniane dopiero w kolejnej kadencji
- **2 grudnia 2015** — Sejm VIII kadencji wybrał 5 kolejnych osób, w tym 3 na stanowiska już obsadzone
- Prezydent odmówił przyjęcia ślubowania od sędziów wybranych w październiku
- **7 maja 2021** — ETPC w sprawie **Xero Flor w Polsce sp. z o.o. przeciwko Polsce** (skarga 4907/18) orzekł, że skład TK z udziałem osoby wybranej na już obsadzone stanowisko **nie jest sądem ustanowionym ustawą** w rozumieniu art. 6 EKPC ([RPO](https://bip.brpo.gov.pl/pl/content/etpcz-7-maja-sprawa-Xero-Flor-sposob-dzialania-polskiego-trybunalu-konstytucyjnego), [FWS](https://forumfws.eu/aktualnosci/2021/05/07/case-xero-flor/))
- wyrok do dziś nie został wykonany ([HFPC](https://hfhr.pl/aktualnosci/polskie-wladze-nie-wykonaly-wyroku-europejskiego-trybunalu-praw-czlowieka-o-wadliwym-skladzie))
- stan w 2026 r.: paraliż orzeczniczy i spór o ślubowanie sędziów ([analiza rp.pl](https://www.rp.pl/sady-i-trybunaly/art43984081-anatomia-paralizu-piec-osi-kryzysu-ktory-niszczy-trybunal-konstytucyjny-analiza))

Konstytucja z 1997 r. nie przewiduje **żadnego** zabezpieczenia: ani kwalifikowanej większości, ani rotacji, ani sankcji za wybór na zajęte stanowisko, ani mechanizmu na wypadek odmowy przyjęcia ślubowania.

**Naprawa.** [`art. 194`](CONSTITUTION.md):

- wybór **większością 3/5** — żadna pojedyncza większość nie obsadzi trybunału samodzielnie
- **rotacja 1/3 składu co 3 lata** — jedna kadencja parlamentu nie wymieni całego trybunału
- kadencja **9 lat, bez reelekcji** — sędzia nie zabiega o drugą kadencję u tych, których orzeczenia kontroluje
- kandydatów zgłaszają **organy sądowe, akademickie i samorządy prawnicze**, nie kluby poselskie; wysłuchanie publiczne
- **mechanizm antyblokujący**: jeśli Sejm nie wybierze w 60 dni, wybiera Zgromadzenie Ogólne Sędziów SN
- **wybór na zajęte stanowisko jest nieważny z mocy prawa** — koniec sporu o „dublerów" na poziomie konstytucyjnym
- **karencja 4 lata** dla posłów, senatorów i członków rządu
- [`art. 144 ust. 6 pkt 2`](CONSTITUTION.md): brak ślubowania w 7 dni = ślubowanie złożone z mocy prawa
- [`art. 195`](CONSTITUTION.md): **losowanie składów** i terminy rozpraw według kolejności wpływu — koniec doboru składu i zamrażania niewygodnych spraw

---

## P-09. Niepublikowanie wyroków

**Co jest zepsute.** Wyrok Trybunału Konstytucyjnego, żeby wywołać skutek, musi zostać ogłoszony — a ogłoszenie zależało faktycznie od decyzji rządu.

**Dowód.** Wyroki wstrzymane przez rząd w 2016 r., opublikowane dopiero **5 czerwca 2018 r.**:

| Wyrok | Data wydania | Data publikacji | Zwłoka |
|---|---|---|---|
| K 47/15 | 9 marca 2016 | 5 czerwca 2018 | 27 miesięcy |
| K 39/16 | 11 sierpnia 2016 | 5 czerwca 2018 | 22 miesiące |
| K 44/16 | 7 listopada 2016 | 5 czerwca 2018 | 19 miesięcy |

Konstytucja z 1997 r. mówi, że orzeczenia „podlegają niezwłocznemu ogłoszeniu" — bez terminu, bez organu zastępczego, bez sankcji, bez skutku na wypadek niewykonania.

**Naprawa.** [`art. 190 ust. 2`](CONSTITUTION.md) i [`art. 88 ust. 3–4`](CONSTITUTION.md): ogłoszenie **z mocy prawa w 3 dni**, bez czyjejkolwiek zgody; akt nieogłoszony w terminie **uważa się za ogłoszony**; zwłoka to delikt konstytucyjny; organ zastępczy publikuje tekst.

---

## P-10. KRS pod kontrolą polityków

**Co jest zepsute.** Od 2018 r. sędziowską część Krajowej Rady Sądownictwa wybiera Sejm, nie sędziowie. Organ mający strzec niezależności sądów jest obsadzany przez tych, przed którymi ma sądy chronić.

**Dowód.**

- ETPC: [Reczkowicz przeciwko Polsce](https://hudoc.echr.coe.int/) (2021) — Izba Dyscyplinarna SN nie była sądem ustanowionym ustawą; [Dolińska-Ficek i Ozimek przeciwko Polsce](https://hudoc.echr.coe.int/fre?i=001-222357) (2021) — to samo wobec Izby Kontroli Nadzwyczajnej
- TSUE (2026): sąd krajowy **musi mieć możliwość zbadania** prawidłowości powołania sędziego, nawet gdy prawo krajowe tego zakazuje; jednocześnie samo powołanie przez nową KRS **nie dyskwalifikuje automatycznie** — konieczna jest indywidualna, całościowa ocena ([HFPC](https://hfhr.pl/aktualnosci/tsue-o-neosedziach), [rp.pl](https://www.rp.pl/sady-i-trybunaly/art44023141-status-neosedziow-przelomowy-wyrok-tsue), [MS](https://www.gov.pl/web/sprawiedliwosc/wyrok-tsue-potwierdzenie-systemowego-problemu-wadliwych-powolan-sedziowskich-w-polsce))
- ustawa naprawcza dotycząca KRS została zakwestionowana przez TK ([rp.pl](https://www.rp.pl/sady-i-trybunaly/art43369881-reforma-krs-niezgodna-z-konstytucja-trybunal-konstytucyjny-zakwestionowal-ustawe-adam-bodnara)) — pętla się domyka: przechwycony trybunał blokuje naprawę organu, który sam został przechwycony

**Kluczowa obserwacja.** Zmiana z 2017 r. była możliwa **zwykłą ustawą**, bo art. 187 Konstytucji nie mówi, **kto** wybiera sędziowskich członków Rady. To luka, nie interpretacja.

**Naprawa.** [`art. 187`](CONSTITUTION.md): 15 sędziów wybieranych **przez sędziów** w wyborach bezpośrednich i tajnych, z reprezentacją wszystkich rodzajów i szczebli sądów • sędziowie stanowią **konstytucyjnie zagwarantowaną większość** składu, czego ustawa nie może zmienić • **kadencja indywidualna**, nieskracalna ustawą • przewodniczącym nie może być polityk • uchwała o przedstawieniu kandydata wymaga uzasadnienia i podlega zaskarżeniu do NSA.

---

## P-11. Prokuratura zrośnięta z rządem

**Co jest zepsute.** Prokurator Generalny jest jednocześnie Ministrem Sprawiedliwości — czynny polityk kieruje ściganiem karnym i może wydawać polecenia w indywidualnych sprawach.

**Dowód.** Konstytucja z 1997 r. **w ogóle nie wspomina o prokuraturze**. Jej ustrój reguluje zwykła ustawa, więc każda większość może go dowolnie przestawić — co się dwukrotnie stało (rozdzielenie urzędów w 2010 r., ponowne połączenie w 2016 r.).

**Naprawa.** [`art. 215a–215c`](CONSTITUTION.md): konstytucjonalizacja prokuratury • **bezwzględny zakaz łączenia urzędu PG z funkcją polityczną** • wybór **3/5 Sejmu** za zgodą Senatu, kadencja **6 lat**, bez reelekcji, karencja 4 lata • odwołanie tylko większością 3/5 albo wyrokiem Trybunału Stanu • **zakaz poleceń politycznych w sprawach indywidualnych**; polecenie co do sposobu zakończenia sprawy tylko pisemnie, z uzasadnieniem, **do akt** • przydział spraw według jawnych kryteriów, odebranie sprawy z uzasadnieniem do akt • PG odpowiada przed Trybunałem Stanu ([`art. 198`](CONSTITUTION.md)).

---

## P-12. Prerogatywa jako narzędzie blokady

**Co jest zepsute.** Prezydent traktuje „prerogatywę" jako prawo do bezterminowej odmowy: niepowoływanie sędziów wskazanych przez KRS, nieprzyjmowanie ślubowania od sędziów TK, nieobsadzanie stanowisk. Brak terminu = brak obowiązku.

**Dowód.** Odmowa przyjęcia ślubowania od trzech sędziów TK wybranych 8 października 2015 r. Konstytucja nie przewiduje terminu ani skutku bezczynności — a art. 126 („czuwa nad przestrzeganiem Konstytucji") bywa powoływany jako samoistna podstawa odmowy.

**Naprawa.** [`art. 126 ust. 4`](CONSTITUTION.md) (czuwanie nad Konstytucją **nie jest samoistną podstawą kompetencji**) • [`art. 144 ust. 5–6`](CONSTITUTION.md) (prerogatywa to **forma wykonania** kompetencji, nie prawo do odmowy; twarde terminy: **30 dni** na powołanie sędziego, **7 dni** na przyjęcie ślubowania; bezskuteczny upływ = skutek następuje z mocy prawa; odmowa tylko pisemna, z uzasadnieniem, pod kontrolą NSA) • [`art. 7 ust. 2–3`](CONSTITUTION.md) i [`art. 189a`](CONSTITUTION.md) (skarga na bezczynność konstytucyjną).

---

## P-13. Prawo łaski bez granic

**Co jest zepsute.** Prawo łaski zastosowano wobec osób **nieprawomocnie** skazanych, przerywając toczące się postępowanie. Sąd Najwyższy uznał to za niedopuszczalne, Trybunał Konstytucyjny orzekł przeciwnie — i spór pozostał nierozstrzygnięty.

**Naprawa.** [`art. 139`](CONSTITUTION.md): łaska **wyłącznie wobec prawomocnie skazanych**, ułaskawienie przedwczesne **bezskuteczne** • obowiązkowe **uzasadnienie**, opinia sądu i stanowisko Prokuratora Generalnego, wszystko jawne • **wyłączenie** przestępstw popełnionych w związku z pełnieniem funkcji publicznej i skazań przez Trybunał Stanu.

---

## P-14. Stan nadzwyczajny, którego nie ma

**Co jest zepsute.** W 2020 r. wprowadzono najdalej idące ograniczenia wolności od 1989 r. — zakaz przemieszczania się, zamknięcie działalności gospodarczej, zakaz zgromadzeń — **bez wprowadzenia stanu nadzwyczajnego**, rozporządzeniami, bez podstawy ustawowej wymaganej przez art. 31 ust. 3, bez odszkodowań i bez przesunięcia wyborów przewidzianego w art. 228 ust. 7.

**Dlaczego to się udało.** Konstytucja nie przewiduje **żadnej sankcji** za faktyczne stosowanie środków nadzwyczajnych bez formalnego stanu nadzwyczajnego. Opłacało się nie wprowadzać stanu klęski żywiołowej.

**Naprawa.** [`art. 228 ust. 8`](CONSTITUTION.md) (stosowanie środków właściwych dla stanu nadzwyczajnego bez jego wprowadzenia = **delikt konstytucyjny**) • [`art. 228 ust. 9`](CONSTITUTION.md) (obligatoryjna kontrola TK **z urzędu** w 30 dni i ponawiana co 90 dni) • [`art. 234a`](CONSTITUTION.md) (zagrożenie epidemiczne wymagające głębszych ograniczeń = podstawa stanu klęski żywiołowej; poza nim ograniczenia tylko ustawą, max. 90 dni; **odszkodowanie** za szkodę z ograniczeń wprowadzonych z naruszeniem tych zasad) • [`art. 233 ust. 4`](CONSTITUTION.md) (każde ograniczenie wygasa z mocy prawa wraz ze stanem).

---

## P-15. Inwigilacja bez kontroli

**Co jest zepsute.** Służby pozyskują dane telekomunikacyjne i internetowe bez uprzedniej zgody sądu i bez obowiązku poinformowania osoby — nigdy, nawet po zakończeniu sprawy. Osoba inwigilowana bezpodstawnie nie ma jak się o tym dowiedzieć, więc nie ma czego zaskarżyć.

**Naprawa.** [`art. 49`](CONSTITUTION.md): **uprzednia zgoda sądu** na każde niejawne pozyskiwanie informacji o osobie; w wypadkach niecierpiących zwłoki zgoda następcza w 5 dni, a jej brak = bezskuteczność i obowiązek zniszczenia materiałów • **obowiązek poinformowania osoby** po ustaniu przyczyn utajnienia, najpóźniej po 5 latach, i prawo skargi do sądu • **coroczne jawne sprawozdanie przed Sejmem** z liczby i podstaw wszystkich takich czynności, w podziale na służby.

---

## P-16. Wydatki poza budżetem

**Co jest zepsute.** Istotna część wydatków publicznych przechodzi przez fundusze poza budżetem państwa (m.in. w BGK), które nie podlegają kontroli parlamentarnej przy uchwalaniu budżetu i nie wliczają się do konstytucyjnego limitu długu z art. 216 ust. 5. Limit 3/5 PKB obowiązuje formalnie, a faktycznie da się go obejść przez wybór formy prawnej.

**Naprawa.** [`art. 216 ust. 6–7`](CONSTITUTION.md) (do długu publicznego wlicza się zobowiązania **wszystkich** podmiotów gwarantowanych przez Skarb Państwa lub spłacanych ze środków publicznych, **niezależnie od formy prawnej**; tworzenie mechanizmów wydatkowych poza kontrolą parlamentarną **niedopuszczalne**) • [`art. 219 ust. 3`](CONSTITUTION.md) (projekt budżetu obejmuje **wszystkie** dochody i wydatki publiczne wraz z planami funduszy, agencji i zobowiązaniami warunkowymi).

---

## P-17. Brak sankcji za delikt konstytucyjny

**Co jest zepsute.** Trybunał Stanu istnieje, ale praktycznie nie działa. Wniosek musi przejść przez Komisję Odpowiedzialności Konstytucyjnej, która może go trzymać bez końca, a decyzję podejmuje większość sejmowa — czyli zwykle ta sama, z której wywodzi się osoba objęta wnioskiem. Naruszenie Konstytucji przez organ państwa nie ma realnej konsekwencji.

**Naprawa.** [`art. 189a`](CONSTITUTION.md) (**skarga na bezczynność konstytucyjną**: TK stwierdza niewykonanie obowiązku, wyznacza termin do 30 dni, a bezskuteczny upływ wywołuje skutki określone w Konstytucji albo stanowi podstawę odpowiedzialności przed Trybunałem Stanu) • [`art. 199–201`](CONSTITUTION.md) (wniosek **1/5 posłów**; Komisja ma **6 miesięcy**, po których wniosek idzie pod obrady z mocy prawa; **przedawnienie nie biegnie** w czasie sprawowania funkcji) • [`art. 145 ust. 3`](CONSTITUTION.md) (Trybunał Stanu orzeka wobec Prezydenta w 6 miesięcy).

---

## Czego tu nie ma

Uczciwie: ten rejestr **nie jest kompletny** i nie jest neutralny.

- Nie obejmuje problemów, których nie da się rozwiązać na poziomie konstytucji (przewlekłość postępowań, jakość kadr, finansowanie sądów, kultura prawna).
- Dobór problemów odzwierciedla pewną diagnozę: że główną chorobą polskiego ustroju jest **podatność instytucji na przechwycenie przez jednorazową większość**. Można postawić inną diagnozę.
- Liczby dotyczące zasobu prawa są twarde i sprawdzalne. Ocena, **co z nich wynika**, już nie.

Brakuje problemu? [Otwórz issue](../.github/ISSUE_TEMPLATE/problem-in-the-law.yml) albo użyj [szablonu zgłoszenia](templates/problem-report.md).

---

## Źródła

- [API ELI Kancelarii Sejmu](https://api.sejm.gov.pl/eli) — zasób i status aktów prawnych
- [ISAP — Internetowy System Aktów Prawnych](https://isap.sejm.gov.pl) — teksty aktów
- Grant Thornton, [Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/) — jakość i objętość legislacji
- Grant Thornton, [Barometr Prawa 2025](https://grantthornton.pl/publikacja/barometr-prawa-edycja-11/)
- [Kryzys wokół Trybunału Konstytucyjnego — kalendarium](https://pl.wikipedia.org/wiki/Kryzys_wok%C3%B3%C5%82_Trybuna%C5%82u_Konstytucyjnego_w_Polsce)
- [Xero Flor w Polsce sp. z o.o. p. Polsce — omówienie RPO](https://bip.brpo.gov.pl/pl/content/etpcz-7-maja-sprawa-Xero-Flor-sposob-dzialania-polskiego-trybunalu-konstytucyjnego)
- [HFPC — niewykonanie wyroku Xero Flor](https://hfhr.pl/aktualnosci/polskie-wladze-nie-wykonaly-wyroku-europejskiego-trybunalu-praw-czlowieka-o-wadliwym-skladzie)
- [HFPC — wyrok TSUE o statusie sędziów powołanych przez nową KRS](https://hfhr.pl/aktualnosci/tsue-o-neosedziach)
- [Rzeczpospolita — anatomia paraliżu TK](https://www.rp.pl/sady-i-trybunaly/art43984081-anatomia-paralizu-piec-osi-kryzysu-ktory-niszczy-trybunal-konstytucyjny-analiza)
