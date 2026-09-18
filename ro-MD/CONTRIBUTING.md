# Cum se depune o modificare

> **TRADUCERE NEOFICIALĂ, PENTRU INFORMARE. Forță obligatorie are textul englez**
> ([`CONTRIBUTING.md`](../CONTRIBUTING.md)). În caz de orice neconcordanță, prevalează textul englez.
> Traducerea a fost realizată automat, cu ajutorul unui model lingvistic, și **nu a fost
> verificată de un traducător autorizat**. Versiunile română, polonă, ucraineană și
> belarusă au același statut: toate sunt traduceri.
>
> Ați găsit o greșeală de traducere? Deschideți un issue: <https://github.com/EXAEE/VRP/issues>

Nu trebuie să fii jurist. Nu trebuie să cunoști git. Trebuie să fii în stare să spui **ce nu este în regulă și ce propui în schimb**.

---

## Calea cea mai scurtă (5 minute, fără git)

1. Intră în [Issues → New issue](../../../issues/new/choose)
2. Alege un șablon — formularul te conduce singur
3. Completează-l. Câmpurile marcate cu `*` sunt obligatorii, restul ajută, dar nu blochează

Asta e tot. Restul se petrece în discuția de sub issue.

---

## Patru feluri de sesizări

### 1. Propunere de modificare în proiectul de constituție

Vrei să schimbi redactarea unui articol, să adaugi unul nou sau să îl înlături pe cel existent.

**Trebuie să arăți:**

- la care articol se referă (sau „articol nou în capitolul X”)
- **ce problemă rezolvă aceasta** — o situație concretă, nu o impresie generală
- redactarea propusă a normei
- ce se va întâmpla dacă lăsăm lucrurile așa cum sunt

**Criteriul de admitere** — propunerea trebuie să treacă [testul din GOVERNANCE.md](GOVERNANCE.md#criteriile-de-evaluare-a-propunerilor). Pe cât se poate de scurt: norma trebuie să fie *executorie* (se poate stabili încălcarea, iar aceasta are un efect), *rezistentă* (funcționează și atunci când puterea o are cineva în care nu ai încredere) și *necesară* (aceasta nu se poate rezolva prin lege).

📄 Șablon: [`templates/constitutional-amendment-proposal.md`](templates/constitutional-amendment-proposal.md)

### 2. Sesizarea unei probleme a dreptului în vigoare

Cunoști o patologie concretă care nu se află în [registrul problemelor](PROBLEM-REGISTER.md).

**Trebuie să arăți:** descrierea mecanismului, **dovada** (o cifră, o hotărâre, o normă, un document — nu „toată lumea știe”), precum și dacă aceasta se poate repara la nivelul constituției sau numai prin lege.

📄 Șablon: [`templates/problem-report.md`](templates/problem-report.md)

### 3. Contradicție în drept

Două norme spun altceva sau o normă trimite în gol.

**Trebuie să arăți:** ambele norme cu legături către ISAP, în ce constă coliziunea și dacă s-a ocupat deja vreo instanță de ea.

📄 Șablon: [`templates/conflict-of-laws-report.md`](templates/conflict-of-laws-report.md)

### 4. Propunere de modificare a unei legi

Constituția este scheletul. Cea mai mare parte a muncii se află în legi.

**Trebuie să arăți:** legea (cu indicativul Dz.U.), norma, modificarea propusă și **evaluarea impactului** — pe cine privește, cât costă, ce se va întâmpla.

📄 Șabloane: [`templates/statutory-amendment-proposal.md`](templates/statutory-amendment-proposal.md) + [`templates/regulatory-impact-assessment.md`](templates/regulatory-impact-assessment.md)

---

## Pull request-uri

Dacă știi git și ai un text gata făcut:

```bash
git clone https://github.com/EXAEE/VRP.git
cd VRP
git checkout -b art-194-rotacja
# editează
git commit -m "art. 194: scurtarea rotației de la 3 la 2 ani"
git push origin art-194-rotacja
```

**Regulile PR-urilor:**

- **Un PR = o singură modificare de fond.** Un PR care schimbă cinci articole deodată va fi trimis înapoi spre despărțire — altfel nu se poate vota asupra lui.
- **Modificarea din `CONSTITUTION.md` necesită o intrare în `RATIONALE.md`.** Un PR fără motivare nu intră.
- **Nu edita manual fișierele din `../prawo/`.** Ele sunt generate. Îndreaptă `../tools/generuj_mape.py` și regenerează-le.
- **Numele ramurii:** `art-<numărul>-<prescurtarea>` sau `rozdz-<numărul>-<prescurtarea>`.
- **Păstrează marcajele** `[1997: art. N — ...]` de la articole. Ele sunt cele care îngăduie compararea proiectului cu starea în vigoare.

---

## Versionarea

| Elementul | Regula |
|---|---|
| Versiunea proiectului | `0.MINOR` până la prima redactare completă, apoi `MAJOR.MINOR` |
| `MINOR` +1 | modificarea conținutului unei norme, adăugarea sau înlăturarea unui articol |
| `MAJOR` +1 | schimbarea concepției constituționale (de ex. trecerea la sistemul cancelarial) |
| Tag git | `v0.1`, `v0.2`, … — fiecare versiune primește tag, textul este înghețat |
| Istoricul articolului | complet în istoricul git: `git log -p --all -S "art. 194"` |

**Fiecare versiune trebuie să poată fi comparată cu cea precedentă.** De aceea numerotarea articolelor este stabilă, iar normele noi primesc numere cu literă (`94a`, `189a`, `215b`), în loc să deplaseze întreaga numerotare.

---

## Cum arată viața unei propuneri

```
issue                → cineva depune o problemă sau o propunere
  ↓ (min. 7 zile)
discuție             → eticheta `do-dyskusji`, oricine se poate pronunța
  ↓
proiect de normă     → eticheta `projekt-przepisu`, ia naștere o redactare concretă
  ↓ (min. 14 zile)
consultare           → eticheta `konsultacja`, ultima șansă de a te împotrivi
  ↓
PR + motivare        → intră în CONSTITUTION.md și RATIONALE.md
  ↓
versiunea +1         → tag, changelog
```

**Termenele minime nu sunt negociabile.** Un proiect care postulează 30 de zile de consultări pentru legi nu poate el însuși să împingă modificări în 24 de ore. Dacă ne grăbim, facem exact ceea ce criticăm.

---

## Regulile discuției

1. **Atacă norma, nu omul.** „Această normă se poate ocoli prin X” — da. „Tipic pentru cineva ca tine” — nu.
2. **Arată mecanismul, nu intenția.** Nu „ei vor face aceasta cu rea-credință”, ci „această normă permite X, pentru că lipsește Y”.
3. **Presupune că va guverna cineva în care nu ai încredere.** Este singurul test cu sens pentru o normă constituțională. Dacă funcționează numai cu bună-credința guvernanților, nu funcționează.
4. **Nu știi — spune că nu știi.** „Nu am nicio idee dacă aceasta este conformă cu dreptul UE” este o contribuție mai valoroasă decât ghicitul.
5. **Citează izvorul.** O afirmație despre dreptul în vigoare fără o legătură către ISAP este o opinie, nu un argument.

---

## Chestiunile controversate

Unele chestiuni nu vor fi tranșate prin argumente, pentru că sunt dispute despre valori, nu despre fapte. În proiect ele sunt marcate cu 🔴 și tratate altfel:

- **nu le înlăturăm din discuție** — a pretinde că nu există este mai rău;
- **descriem variantele**, fiecare cu o înfățișare cinstită a consecințelor, inclusiv a celor incomode pentru autorul variantei;
- **nu le tranșăm în repozitoriu** — schița arată opțiunile, alegerea aparține procesului politic cu mandat adevărat.

Marcate în prezent: art. 18, art. 237 alin. 3, art. 239.

---

## Ce nu acceptăm

- propuneri fără indicarea problemei („pentru că așa va fi mai bine”)
- norme a căror încălcare nu se poate stabili („autoritățile au grijă de binele cetățenilor”)
- modificări care adaugă în constituție materie de nivelul legii (constituția nu este un cod)
- conținuturi care aduc atingere demnității unor persoane sau grupuri
- PR-uri care schimbă manual fișierele generate din `../prawo/`
