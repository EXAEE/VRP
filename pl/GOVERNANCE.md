# Jak zapadają decyzje

> **TŁUMACZENIE NIEOFICJALNE, INFORMACYJNE. Moc wiążącą ma tekst angielski**
> ([`GOVERNANCE.md`](../GOVERNANCE.md)). W razie jakiejkolwiek rozbieżności rozstrzyga tekst angielski.
> Tłumaczenie wykonano maszynowo, z pomocą modelu językowego, i **nie sprawdził go
> tłumacz przysięgły**. Wersje polska, ukraińska, białoruska i rumuńska mają ten sam
> status: wszystkie są tłumaczeniami.
>
> Błąd w tłumaczeniu? Otwórz issue: <https://github.com/EXAEE/VRP/issues>

Projekt konstytucji, którego autorzy nie potrafią opisać własnego procesu decyzyjnego, nie zasługuje na zaufanie. Ten dokument opisuje nasz.

---

## Zasada podstawowa

**Stosujemy do siebie to, czego wymagamy od państwa.**

Projekt postuluje 30 dni konsultacji, jawny ślad legislacyjny i uzasadnianie odrzucenia uwag. Robimy dokładnie to samo u siebie. Jeśli zaczniemy przepychać zmiany po nocy, bo „to oczywiste" — projekt traci sens, niezależnie od jakości tekstu.

---

## Kryteria oceny propozycji

Każda propozycja zmiany w projekcie konstytucji przechodzi przez pięć pytań. Odpowiedź „nie" na którekolwiek to podstawa odrzucenia.

### 1. Test wykonalności
> Czy da się stwierdzić, że przepis został naruszony, i czy naruszenie ma skutek?

Przepis typu „władze publiczne dbają o dobro wspólne" nie przechodzi. Nie da się go naruszyć, więc nie da się go wyegzekwować, więc jest ozdobą.

Przepis przechodzi, jeśli odpowiada na trzy pytania: **kto** ma coś zrobić, **do kiedy**, i **co się stanie, jeśli tego nie zrobi**.

### 2. Test wrogiej większości
> Czy przepis działa również wtedy, gdy władzę sprawuje ktoś, komu autor przepisu nie ufa?

Jedyny sensowny test przepisu ustrojowego. Przepis zaprojektowany przy założeniu dobrej woli rządzących nie jest przepisem ustrojowym, tylko życzeniem.

Praktycznie: weź proponowany przepis i wyobraź sobie, że stosuje go rząd, którego się boisz. Jeśli daje mu narzędzie — przerób.

### 3. Test konieczności konstytucyjnej
> Czy naprawdę musi to być w konstytucji?

Konstytucja to nie kodeks. Jeśli sprawę da się załatwić ustawą i nie ma ryzyka, że większość ustawą ją zepsuje — do ustawy.

Do konstytucji wchodzi to, co **musi być poza zasięgiem zwykłej większości**.

**Test negatywny:** czy w ciągu ostatnich 20 lat ktoś to zepsuł ustawą? Jeśli tak — argument za konstytucjonalizacją jest mocny. Przykład: sposób wyboru KRS. Konstytucja z 1997 r. nie mówiła, kto wybiera sędziowskich członków. Wystarczyła zwykła ustawa z 2017 r. To luka, nie interpretacja.

### 4. Test skutków ubocznych
> Co jeszcze ten przepis umożliwia, oprócz tego, co miał umożliwić?

Każdy przepis ustrojowy ma zastosowania, których autor nie przewidział. Propozycja musi wymieniać co najmniej jedno takie zastosowanie i wyjaśniać, dlaczego jest akceptowalne.

### 5. Test spójności
> Czy przepis nie kłóci się z innym przepisem projektu?

Konkretnie: czy nie tworzy pętli kompetencyjnej (organ A zależy od B, B od C, C od A), czy terminy się nie wykluczają, czy nie duplikuje istniejącego przepisu.

---

## Kto rozstrzyga

Uczciwie: **na etapie 0.x rozstrzyga osoba prowadząca repozytorium.** Nie ma tu demokracji, bo nie ma jeszcze społeczności, w której demokracja miałaby sens. Udawanie inaczej byłoby ściemą.

Co z tego wynika:

- **decyzje są uzasadniane publicznie** — odrzucenie propozycji dostaje komentarz z podaniem, który test i dlaczego oblała;
- **dyskusja jest jawna i nieusuwalna** — issues i komentarze zostają, także te przegrane;
- **sprzeciw jest odnotowywany w tekście** — jeśli ktoś zgłosił poważny argument przeciw przyjętemu rozwiązaniu, ląduje on w `RATIONALE.md` w sekcji „argumenty przeciw", nie znika.

**Docelowo** (od wersji 1.0, jeśli projekt dożyje): decyzje merytoryczne podejmuje zespół redakcyjny złożony z osób o udokumentowanym wkładzie, głosowaniem, z publicznym protokołem. Zasady zostaną dopisane, kiedy będzie kogo zebrać.

---

## Ślad decyzyjny

Dla każdej przyjętej zmiany zostaje:

| Element | Gdzie |
|---|---|
| kto zgłosił i kiedy | issue |
| jakie były argumenty za i przeciw | komentarze pod issue |
| dlaczego przyjęto to brzmienie | `RATIONALE.md` |
| kto i kiedy wprowadził do tekstu | historia gita |
| w której wersji się pojawiło | tag + changelog |

To ten sam ślad legislacyjny, którego projekt wymaga od państwa w [art. 94i](CONSTITUTION.md).

---

## Konflikt interesów

Osoba zgłaszająca propozycję, która wpływa na jej sytuację zawodową lub majątkową, **podaje to w zgłoszeniu**. Nie dyskwalifikuje — sędzia proponujący przepis o sądach zwykle wie więcej niż ktokolwiek inny. Ale ma być jawne.

---

## Czego ten projekt nie rozstrzyga

Repozytorium nie ma mandatu demokratycznego. Nie może i nie będzie rozstrzygać sporów o wartości — o aborcję, o małżeństwo, o relacje państwo–kościół, o stosunek do przeszłości.

Co robimy zamiast: **opisujemy warianty**, każdy z uczciwym rachunkiem konsekwencji, także tych niewygodnych dla autora wariantu. Wybór należy do procesu z prawdziwym mandatem — parlamentu, referendum, konstytuanty.

Draft, który po cichu rozstrzyga spór światopoglądowy i podaje to jako „rozwiązanie techniczne", jest nieuczciwy. Takie miejsca są w tekście oznaczone 🔴.

---

## Jak ten dokument się zmienia

Zmiana GOVERNANCE.md wymaga issue z etykietą `governance`, 14 dni dyskusji i uzasadnienia. Bo inaczej reguły gry można zmienić w trakcie gry — a to jest dokładnie ta patologia, przeciw której powstał ten projekt.
