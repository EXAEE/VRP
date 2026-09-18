# Jak zgłosić zmianę

> **TŁUMACZENIE NIEOFICJALNE, INFORMACYJNE. Moc wiążącą ma tekst angielski**
> ([`CONTRIBUTING.md`](../CONTRIBUTING.md)). W razie jakiejkolwiek rozbieżności rozstrzyga tekst angielski.
> Tłumaczenie wykonano maszynowo, z pomocą modelu językowego, i **nie sprawdził go
> tłumacz przysięgły**. Wersje polska, ukraińska, białoruska i rumuńska mają ten sam
> status: wszystkie są tłumaczeniami.
>
> Błąd w tłumaczeniu? Otwórz issue: <https://github.com/EXAEE/VRP/issues>

Nie musisz być prawnikiem. Nie musisz znać gita. Musisz umieć powiedzieć **co jest nie tak i co proponujesz zamiast**.

---

## Ścieżka najkrótsza (5 minut, bez gita)

1. Wejdź w [Issues → New issue](../../../issues/new/choose)
2. Wybierz szablon — formularz sam poprowadzi
3. Wypełnij. Pola oznaczone `*` są obowiązkowe, reszta pomaga, ale nie blokuje

To wszystko. Reszta dzieje się w dyskusji pod issue.

---

## Cztery rodzaje zgłoszeń

### 1. Propozycja zmiany w projekcie konstytucji

Chcesz zmienić brzmienie artykułu, dodać nowy albo usunąć istniejący.

**Musisz podać:**

- którego artykułu dotyczy (albo „nowy artykuł w rozdziale X")
- **jaki problem to rozwiązuje** — konkretną sytuację, nie ogólne wrażenie
- proponowane brzmienie przepisu
- co się stanie, jeśli zostawimy jak jest

**Kryterium przyjęcia** — propozycja musi przejść [test z GOVERNANCE.md](GOVERNANCE.md#kryteria-oceny-propozycji). Najkrócej: przepis musi być *wykonalny* (da się stwierdzić naruszenie i ma ono skutek), *odporny* (działa też wtedy, gdy władzę ma ktoś, komu nie ufasz) i *konieczny* (nie da się tego załatwić ustawą).

📄 Szablon: [`templates/constitutional-amendment-proposal.md`](templates/constitutional-amendment-proposal.md)

### 2. Zgłoszenie problemu obecnego prawa

Znasz konkretną patologię, której nie ma w [rejestrze problemów](PROBLEM-REGISTER.md).

**Musisz podać:** opis mechanizmu, **dowód** (liczba, wyrok, przepis, dokument — nie „wszyscy wiedzą"), oraz czy da się to naprawić na poziomie konstytucji, czy tylko ustawą.

📄 Szablon: [`templates/problem-report.md`](templates/problem-report.md)

### 3. Sprzeczność w prawie

Dwa przepisy mówią co innego, albo przepis odsyła w próżnię.

**Musisz podać:** oba przepisy z linkami do ISAP, na czym polega kolizja, i czy któryś sąd już się nią zajmował.

📄 Szablon: [`templates/conflict-of-laws-report.md`](templates/conflict-of-laws-report.md)

### 4. Propozycja zmiany ustawy

Konstytucja to szkielet. Większość roboty jest w ustawach.

**Musisz podać:** ustawę (z sygnaturą Dz.U.), przepis, proponowaną zmianę i **ocenę skutków** — kogo dotyczy, ile kosztuje, co się stanie.

📄 Szablony: [`templates/statutory-amendment-proposal.md`](templates/statutory-amendment-proposal.md) + [`templates/regulatory-impact-assessment.md`](templates/regulatory-impact-assessment.md)

---

## Pull requesty

Jeśli umiesz gita i masz gotowy tekst:

```bash
git clone https://github.com/EXAEE/VRP.git
cd VRP
git checkout -b art-194-rotacja
# edytuj
git commit -m "art. 194: skrócenie rotacji z 3 do 2 lat"
git push origin art-194-rotacja
```

**Zasady PR-ów:**

- **Jeden PR = jedna zmiana merytoryczna.** PR zmieniający pięć artykułów naraz zostanie odesłany do rozbicia — inaczej nie da się o nim głosować.
- **Zmiana w `CONSTITUTION.md` wymaga wpisu w `RATIONALE.md`.** PR bez uzasadnienia nie wchodzi.
- **Nie edytuj ręcznie plików w `prawo/`.** Są generowane. Popraw `tools/generuj_mape.py` i przegeneruj.
- **Nazwa gałęzi:** `art-<numer>-<skrót>` albo `rozdz-<numer>-<skrót>`.
- **Zachowaj oznaczenia** `[1997: art. N — ...]` przy artykułach. To one pozwalają porównać projekt z obowiązującym stanem.

---

## Wersjonowanie

| Element | Zasada |
|---|---|
| Wersja projektu | `0.MINOR` do czasu pierwszej pełnej redakcji, potem `MAJOR.MINOR` |
| `MINOR` +1 | zmiana treści przepisu, dodanie lub usunięcie artykułu |
| `MAJOR` +1 | zmiana koncepcji ustrojowej (np. przejście na system kanclerski) |
| Tag gita | `v0.1`, `v0.2`, … — każda wersja tagowana, tekst zamrożony |
| Historia artykułu | pełna w historii gita: `git log -p --all -S "art. 194"` |

**Każda wersja musi dać się porównać z poprzednią.** Dlatego numeracja artykułów jest stabilna, a nowe przepisy dostają numery z literą (`94a`, `189a`, `215b`) zamiast przesuwać całą numerację.

---

## Jak wygląda życie propozycji

```
issue                → ktoś zgłasza problem lub propozycję
  ↓ (min. 7 dni)
dyskusja             → etykieta `do-dyskusji`, każdy może się wypowiedzieć
  ↓
projekt przepisu     → etykieta `projekt-przepisu`, powstaje konkretne brzmienie
  ↓ (min. 14 dni)
konsultacja          → etykieta `konsultacja`, ostatnia szansa na sprzeciw
  ↓
PR + uzasadnienie    → wchodzi do CONSTITUTION.md i RATIONALE.md
  ↓
wersja +1            → tag, changelog
```

**Terminy minimalne są nienegocjowalne.** Projekt, który postuluje 30 dni konsultacji dla ustaw, nie może sam przepychać zmian w 24 godziny. Jeśli nam się spieszy, robimy dokładnie to, co krytykujemy.

---

## Zasady dyskusji

1. **Atakuj przepis, nie człowieka.** „Ten przepis da się obejść przez X" — tak. „Typowe dla kogoś takiego jak ty" — nie.
2. **Podaj mechanizm, nie intencję.** Nie „oni to zrobią w złej wierze", tylko „ten przepis pozwala na X, bo brakuje Y".
3. **Załóż, że rządzić będzie ktoś, komu nie ufasz.** To jedyny sensowny test przepisu ustrojowego. Jeśli działa tylko przy dobrej woli rządzących, nie działa.
4. **Nie wiesz — powiedz, że nie wiesz.** „Nie mam pojęcia, czy to jest zgodne z prawem UE" jest wartościowszym wkładem niż zgadywanie.
5. **Cytuj źródło.** Twierdzenie o obowiązującym prawie bez linku do ISAP to opinia, nie argument.

---

## Kwestie sporne

Niektóre sprawy nie zostaną rozstrzygnięte przez argumenty, bo to spory o wartości, nie o fakty. W projekcie są oznaczone 🔴 i traktowane inaczej:

- **nie usuwamy ich z dyskusji** — udawanie, że nie istnieją, jest gorsze;
- **opisujemy warianty**, każdy z uczciwym przedstawieniem konsekwencji, także niewygodnych dla autora wariantu;
- **nie rozstrzygamy ich w repozytorium** — draft pokazuje opcje, wybór należy do procesu politycznego z prawdziwym mandatem.

Aktualnie oznaczone: art. 18, art. 237 ust. 3, art. 239.

---

## Czego nie przyjmujemy

- propozycji bez wskazania problemu („bo tak będzie lepiej")
- przepisów, których naruszenia nie da się stwierdzić („władze dbają o dobro obywateli")
- zmian dopisujących do konstytucji materii ustawowej (konstytucja to nie kodeks)
- treści naruszających godność osób lub grup
- PR-ów zmieniających wygenerowane pliki w `prawo/` ręcznie
