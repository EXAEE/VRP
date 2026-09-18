# Dreptul a patru state în cifre

> **TRADUCERE NEOFICIALĂ, PENTRU INFORMARE. Forță obligatorie are textul englez**
> ([`COMPARISON.md`](../prawo/COMPARISON.md)). În caz de orice neconcordanță, prevalează textul englez.
> Traducerea a fost realizată automat, cu ajutorul unui model lingvistic, și **nu a fost
> verificată de un traducător autorizat**. Versiunile română, polonă, ucraineană și
> belarusă au același statut: toate sunt traduceri.
>
> Ați găsit o greșeală de traducere? Deschideți un issue: <https://github.com/EXAEE/VRP/issues>

Situația fondului de drept al Poloniei, Ucrainei, Belarusului și Moldovei — pornind
de la aceleași întrebări, dar **nu de la aceleași date**, fiindcă cele patru state
își numără dreptul prin patru metode diferite.

Date brute: [`statystyki.json`](../prawo/statystyki.json) (PL), [`statystyki-ua.json`](../prawo/statystyki-ua.json),
[`statystyki-by.json`](../prawo/statystyki-by.json), [`statystyki-md.json`](../prawo/statystyki-md.json).
Fiecare fișier cuprinde câte o secțiune separată `zastrzezenia` și `brak_danych`.

---

## Înainte de a privi tabelul

**Aceste cifre nu sunt direct comparabile și nimeni nu ar trebui să pretindă că sunt.**
Aceasta nu este o rezervă pusă pentru orice eventualitate — este concluzia
principală a acestei comparații.

| Statul | Ce numără de fapt registrul |
|---|---|
| **Polonia** | Calificare completă: fiecare act are un statut stabilit „în vigoare / abrogat”. API ELI al Cancelariei Seimului îl indică direct. |
| **Ucraina** | Statut are doar o parte a bazei. **43% dintre înregistrări (125 852) au starea „nedeterminată”.** Cifra celor „în vigoare” este așadar o limită inferioară, nu un rezultat. |
| **Belarus** | Registrul **nu publică deloc** numărul actelor în vigoare. Disponibile sunt numerele de documente din băncile de date — împreună cu cele abrogate. |
| **Moldova** | Registrul **nu cunoaște categoria „în vigoare”**. Filtrul de statut este defect: interogarea privind actele abrogate întoarce același rezultat ca interogarea fără filtru. |

Trei state din patru nu sunt în stare să răspundă la întrebarea „cât drept este
în vigoare la noi”. Aceasta este, în sine, un fapt despre starea acestor sisteme de drept —
și primul argument pentru ceea ce spune [`PROBLEM-REGISTER.md`](PROBLEM-REGISTER.md):
**dreptul care nu poate fi numărat nu poate fi nici cunoscut.**

---

## Ce se poate compara

Trei lucruri rezistă comparației, fiindcă înseamnă pretutindeni același lucru.

### Legi în vigoare

| Statul | Legi în vigoare | Izvorul |
|---|---:|---|
| Polonia | **3 647** (dintre care 1 170 de fond și 2 477 de modificare) | API ELI |
| Ucraina | **6 806** | zakon.rada.gov.ua |
| Belarus | lipsă de date *(2 488 de coduri și legi **înregistrate** din 1999, situația la 29.12.2018)* | pravo.by |
| Moldova | lipsă de date *(6 622 de legi **în registru din 1989**, dintre care 321 marcate ca abrogate — marcajul este incomplet)* | legis.md |

Polonia este singurul dintre cele patru state care separă legile **de fond**
de cele **de modificare**. Această distincție este aici esențială: din cele 3 647 de legi
poloneze în vigoare, **două treimi sunt legi care doar modifică alte legi**.
Niciunul dintre celelalte trei registre nu permite măcar punerea acestei întrebări.

### Coduri în vigoare

| Statul | Coduri | Observație |
|---|---:|---|
| Polonia | — | dreptul polonez nu ține în registru o categorie separată „cod” |
| Ucraina | **24** „Кодекс України” + 49 de alte coduri | indicate direct de registru |
| Belarus | **26** | calculate din lista „Действующие кодексы” |
| Moldova | lipsă de date *(43 de poziții în registru, printre care coduri sovietice și titluri ale Codului fiscal numărate separat)* | — |

### Constituția: vechimea și numărul modificărilor

| Statul | Adoptată | Modificări | Ultima modificare |
|---|---|---:|---|
| Polonia | 2 aprilie 1997 | 2 | 2009 |
| Ucraina | 28 iunie 1996 | **9 redacții** | în vigoare de la 1.01.2020 |
| Belarus | 15 martie 1994 | **3 referendumuri** (1996, 2004, 2022) | 2022 |
| Moldova | 29 iulie 1994 | **16 acte de modificare** (14 legi + 2 hotărâri ale CC), 13 redacții | 2024 |

Constituția poloneză este **cea mai tânără și cel mai rar modificată** dintre cele patru.
Proiectul celei de-A V-a Republici susține că aceasta nu este o calitate în sine:
constituția din 1997 nu a dat greș pentru că principiile ei ar fi fost rele, ci
pentru că **a presupus buna-credință** a actorilor în loc să înscrie termene și consecințe.
Argumentarea: [`RATIONALE.md`](RATIONALE.md).

---

## Fluxul de drept nou

Aici comparația este și mai slabă, fiindcă fiecare stat publică altceva
și în alt loc. Dăm cifrele împreună cu ceea ce PRIVESC.

| Statul | 2024 | 2025 | Ce numără |
|---|---:|---:|---|
| Polonia | 1 984 | 1 900 | poziții din Dziennik Ustaw (legi + ordonanțe + acte oficiale) |
| Ucraina | 7 611 | 7 931 | **toate** documentele din baza ВРУ, ale tuturor emitenților și rangurilor |
| Ucraina — numai legile | 226 | 188 | tipul „Закон” în registru |
| Belarus | lipsă de date | lipsă de date | registrul nu publică agregate anuale |
| Belarus — legi pe sesiuni | 31 *(sesiunea I 2024)* | 64 *(sesiunea a II-a 2024–2025)* | **perioade de sesiune, nu ani** |
| Moldova | 2 874 | 2 830 | poziții din Monitorul Oficial, părțile I–III |

**Două capcane în acest tabel.** Cele 7 611 ucrainene nu sunt de șase ori mai multe decât
cele 1 984 poloneze — este altă unitate: documente ale tuturor organelor într-o singură
bază față de poziții ale unui singur promulgator. Cele 2 874 moldovenești cuprind partea a III-a
a Monitorului Oficial, adică acte departamentale care în Polonia ajung în Monitor
Polski și în monitoarele oficiale ale miniștrilor, iar nu în Dziennik Ustaw.

---

## Accesibilitatea datelor — un rezultat separat al acestei comparații

Cât de greu a fost ca aceste cifre să fie obținute spune despre state mai mult decât cifrele înseși.

| Statul | API public | Pagină de statistici | Acces din străinătate |
|---|---|---|---|
| Polonia | **da** — [API ELI](https://api.sejm.gov.pl/eli), deschis, documentat | da | fără piedici |
| Ucraina | date deschise pe [data.rada.gov.ua](https://data.rada.gov.ua) | **da** — registrul are propriile pagini de statistici | fără piedici |
| Belarus | **nu** | **nu** | **blocat** — pravo.by întoarce HTTP 403, etalonline.by nu răspunde |
| Moldova | **nu** (doar terminații AJAX instabile, legate de sesiune) | **nu** — singurul contor este rezultatul unei interogări concrete | în spatele Cloudflare; PDF-urile complete ale Monitorului Oficial **contra cost** (suma nu este confirmată de niciunul dintre fișierele de date) |

Cifrele belaruse din această comparație provin din **arhiva internetului**
și din PDF-urile oficiale ale parlamentului, fiindcă registrul nu poate fi citit din exterior.
Cele moldovenești — din contorul motorului de căutare, prin browser, fiindcă citirea
automată este blocată.

**Două state din patru îngreunează numărarea propriului drept.** Unul dintre ele
ia în plus bani pentru accesul la monitorul oficial.

---

## Ce NU spune această comparație

- **Nu spune în care stat este „prea mult drept”.** Numărul de acte în sine nu
  este o măsură a calității și nici a excesului — o lege cu două articole se numără la
  fel ca un cod.
- **Nu compară conținuturi.** Este o comparație a fondului, nu o evaluare a soluțiilor.
- **Nu cuprinde actele de drept local** dincolo de ceea ce registrele însele includ
  în contoarele lor. Belarus ține o bancă de date separată pentru actele organelor
  locale; Polonia, Ucraina și Moldova le numără altfel sau deloc. O versiune
  anterioară a acestei secțiuni dădea o cifră pentru banca belarusă pe care
  niciunul dintre fișierele de date de mai jos nu o confirmă — cifra a fost
  eliminată, nu lăsată să stea.
- **Nu este actuală mai mult decât până la următoarea citire.** Câmpul `stan_na`
  îl au trei din cele patru fișiere JSON, toate cu data 2026-09-17. Fișierul
  polonez nu îl are — cifrele lui au fost citite din API ELI al Cancelariei
  Seimului în august 2026, iar câmpul lipsă este un gol în date, nu o decizie.
- **Rândul despre constituția Belarusului este contestat chiar de sursa proprie.**
  Textul oficial numește trei referendumuri; baza de date ЭТАЛОН nu separă o
  ediție din 1996 și arată în schimb o lege de modificare din 2021 pe care niciun
  antet nu o menționează. Tabelul dă numărul oficial; `statystyki-by.json`
  înregistrează discrepanța în câmpul `rozbieznosc`.

---

*Situația la 17 septembrie 2026. Metodologia și rezervele pentru fiecare cifră —
în fișierele JSON de lângă acest document.*
