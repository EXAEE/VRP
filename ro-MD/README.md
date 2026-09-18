# A V-a Republică — Constituția

> **TRADUCERE DE LUCRU, NEOFICIALĂ.** Forță obligatorie are exclusiv textul polonez
> ([`README.md`](../README.md)). Această traducere a fost realizată automat, cu ajutorul unui
> model lingvistic, și **nu a fost verificată de un traducător autorizat**. În caz de
> neconcordanță între acest text și originalul polonez, prevalează originalul polonez.
>
> Ați găsit o greșeală de traducere? Deschideți un issue: <https://github.com/EXAEE/VRP/issues>
> Ramura `VCWROEU`, stare la 17 septembrie 2026.

Proiect deschis, cetățenesc, al noii Constituții a Republicii Polone, împreună cu **harta întregului drept în vigoare** și cu instrumente pentru depunerea modificărilor.

> **Statutul: versiunea 0.1, prima schiță.** Nimic de aici nu este stabilit. Acest proiect nu are
> susținere politică, nu reprezintă niciun partid și nu a fost adoptat de nimeni.
> Este un punct de plecare pentru discuție, nu încheierea ei.

---

## 🏛️ A Cincea Comunitate — o singură constituție a patru state

Un document separat, **proiectul 0.2**: constituțiile Poloniei, Ucrainei, Belarusului
și Moldovei, împreună cu proiectul civic din acest depozit, **reunite într-un singur
text** al unei federații parlamentare. 240 de articole în 14 titluri, fiecare cu
marcajul sursei sale.

| | |
|---|---|
| **Directorul** | [`commonwealth/`](../commonwealth/) |
| **Textul autentic** | [cel englez](../commonwealth/CONSTITUTION.md) — așa dispune art. 240 alin. (5) al proiectului însuși |
| **În română** | [Constituția](../commonwealth/ro-MD/CONSTITUTION.md) · [Justificarea](../commonwealth/ro-MD/RATIONALE.md) |
| **Vicii rămase deschise** | [DEFECTS.md](../commonwealth/DEFECTS.md) |

**Nu este o versiune nouă a proiectului polonez.** [`KONSTYTUCJA.md`](KONSTYTUCJA.md)
rămâne ceea ce a fost — un proiect de constituție **pentru Polonia**, versiunea 0.1.

Din Belarus s-a preluat **numai procedura**. Ideologia de stat, pedeapsa cu moartea,
imunitatea fostului președinte și organul așezat deasupra parlamentului sunt **numite
explicit ca excluse** (art. 225 alin. 2).

Proiectul **numește el însuși, în art. 239, patru obstacole pe care nicio formulare nu
le poate înlătura**, iar două dintre ele privesc direct Republica Moldova: neutralitatea
permanentă din art. 11 alin. (2) al Constituției sale, modificabilă doar prin referendum,
și **Legea 344/1994 privind statutul juridic special al Găgăuziei, art. 1 alin. (4)**.
De aceea art. 228 alin. (4) al proiectului condiționează ratificarea Republicii Moldova
de consimțământul propriu al Găgăuziei, exprimat cu majoritatea cerută de propria ei lege.

---

## Ce se află aici

| Fișierul | Ce cuprinde |
|---|---|
| [**KONSTYTUCJA.md**](KONSTYTUCJA.md) | Schița constituției. 13 capitole, fiecare articol marcat față de textul din anul 1997. |
| [**REJESTR-PROBLEMOW.md**](REJESTR-PROBLEMOW.md) | 17 patologii numărabile ale dreptului în vigoare — cu cifre, izvoare și indicarea normei care le repară |
| [**UZASADNIENIE.md**](UZASADNIENIE.md) | De ce fiecare modificare arată așa și nu altfel. De asemenea: ce este controversat și care sunt variantele |
| [**prawo/MAPA-PRAWA.md**](../prawo/MAPA-PRAWA.md) | Lista **tuturor celor 3 647 de legi în vigoare** cu legături către ISAP și către textele oficiale |
| [**CONTRIBUTING.md**](CONTRIBUTING.md) | Cum se depune o modificare — pas cu pas, chiar dacă nu ești jurist și nu cunoști git |
| [**GOVERNANCE.md**](GOVERNANCE.md) | Cum se iau deciziile. Cine tranșează disputa și în ce temei |
| [**szablony/**](szablony) | Modele gata făcute: propunere de modificare, evaluarea impactului reglementării, sesizarea unei contradicții în drept |
| [**tools/**](../tools) | Scripturi care descarcă și prelucrează datele din API-ul Seimului |

---

## Amploarea problemei într-un singur tabel

Date descărcate mașinal din [API ELI al Cancelariei Seimului](https://api.sejm.gov.pl/eli), situația: august 2026:

| | |
|---|---:|
| Poziții publicate în Monitorul Oficial (Dziennik Ustaw) din anul 1918 | **97 667** |
| Acte rămase în vigoare | **20 446** |
| Legi în vigoare | **3 647** |
| → dintre acestea, legi de fond | **1 170** |
| → dintre acestea, **numai legi de modificare** | **2 477** |
| Ordonanțe în vigoare | **10 982** |
| Legi de fond anterioare anului 1990 încă în vigoare | **128** |

**La o lege de fond revin 2,1 legi de modificare în vigoare.**
În Polonia dreptul nu se scrie — se lipește peste cel existent, până când încetează să mai fie inteligibil.

Verifică singur:
```bash
python3 ../tools/pobierz_ustawy.py    # ~2 min
python3 ../tools/generuj_mape.py
```

---

## Premisele principale ale schiței 0.1

Varianta **„repararea anului 1997”** — rămâne regimul parlamentar-cabinetar, se adaugă siguranțe ferme:

1. **Instituții rezistente la acaparare.** Tribunalul Constituțional ales cu majoritate de 3/5, cu rotația unei treimi din compunere la fiecare 3 ani și cu mandat de 9 ani, fără realegere. O singură majoritate parlamentară nu poate ocupa tribunalul.
2. **Consiliul Național al Magistraturii se întoarce la judecători.** 15 membri judecători aleși de judecători, prin alegeri directe, cu majoritate garantată constituțional în Consiliu.
3. **Procuratura tăiată de la politică.** Constituționalizare, interdicție absolută a cumulării funcției de Procuror General cu orice funcție politică, interzicerea ordinelor în cauze individuale.
4. **Sfârșitul „prerogativei ca blocaj”.** Termene ferme pentru numirea judecătorului (30 de zile) și pentru primirea jurământului (7 zile). Împlinirea fără efect a termenului = efectul se produce de drept.
5. **Publicarea de drept.** Hotărârea Tribunalului Constituțional și fiecare act normativ se publică în 3 zile, fără acordul nimănui. Actul nepublicat în termen se consideră publicat.
6. **Disciplină legislativă constituțională** — noul capitol III: vacatio legis minim, interzicerea amendamentelor strecurate, interzicerea legilor colective, texte consolidate obligatorii, amprenta legislativă, revizuirea fiecărei legi o dată la 10 ani, bilanțul poverii de reglementare.
7. **Un drept nou: dreptul la un drept inteligibil** (art. 61a). Nimeni nu trebuie să cumpere accesul la conținutul dreptului care îl obligă.

Motivarea completă: [UZASADNIENIE.md](UZASADNIENIE.md).

---

## Ce nu face acest proiect

Cinstit, ca să nu fie neînțelegeri:

- **Nu tranșează disputele privitoare la concepția despre lume.** Art. 18 a fost preluat fără modificări nu pentru că aceasta ar fi o tranșare, ci pentru că schița nu are mandatul de a tranșa în locul participanților. Variantele sunt descrise, alegerea aparține discuției.
- **Nu are o soluție pentru problema neojudecătorilor.** Art. 239 este o schiță și un punct deschis. Fiecare variantă are un cost serios — descris în motivare.
- **Nu este complet.** Articolele preluate fără modificări sunt, în versiunea 0.1, marcate în bloc, nu redactate pe larg. Aceasta este o sarcină pentru versiunea 0.2.
- **Nu are susținere juridică.** Schița a apărut ca punct de plecare. Necesită trecerea în revistă de către constituționaliști, legiuitori și practicieni. Dacă ești unul dintre ei — [pe aici](CONTRIBUTING.md).

---

## Cum te poți implica

Nu trebuie să cunoști git și nici să fii jurist.

| Vreau… | Fă asta |
|---|---|
| să propun modificarea unui articol | [deschide un issue „Propunere de modificare”](../../../issues/new?template=propozycja-zmiany.yml) |
| să semnalez o patologie a dreptului în vigoare | [issue „Problema dreptului”](../../../issues/new?template=problem-prawa.yml) |
| să indic o contradicție între legi | [issue „Contradicție în drept”](../../../issues/new?template=sprzecznosc.yml) |
| să îndrept o greșeală din harta dreptului | [issue „Greșeală în hartă”](../../../issues/new?template=blad-mapy.yml) |
| pur și simplu să discut | [Discussions](../../../discussions) |
| să aduc un text gata făcut | [pull request](CONTRIBUTING.md#pull-request-uri) |

Regulile discuției, criteriile de evaluare a propunerilor și modul de tranșare a disputelor: [GOVERNANCE.md](GOVERNANCE.md).

---

## Izvoarele datelor

- [API ELI al Cancelariei Seimului](https://api.sejm.gov.pl/eli) — fondul și statutul tuturor actelor din Monitorul Oficial (Dz.U.)
- [ISAP](https://isap.sejm.gov.pl) — textele actelor normative
- [Constituția RP din 2 aprilie 1997](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970780483) — Dz.U. 1997 nr. 78 poz. 483
- Grant Thornton, [Barometrul Dreptului](https://grantthornton.pl/publikacja/barometr-prawa-edycja-11/) — calitatea legiferării

## Licența

Conținutul: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pl). Codul din `../tools/`: MIT.
Folosește-l, prelucrează-l, contestă-l.

---

## 🌍 Limbi · Języki

| | |
|---|---|
| 🇵🇱 **Polski** (original, obligatoriu) | [`../README.md`](../README.md) |
| 🇺🇦 **Українська** | [`../uk/README.md`](../uk/README.md) |
| 🇧🇾 **Беларуская** | [`../be/README.md`](../be/README.md) |
| 🇲🇩 **Română (MD)** | sunteți aici |

Dreptul celor patru state în cifre: [`POROWNANIE.md`](POROWNANIE.md) ·
Despre această ramură: [`VCWROEU.md`](VCWROEU.md)
