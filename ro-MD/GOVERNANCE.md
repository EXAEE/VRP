# Cum se iau deciziile

> **TRADUCERE DE LUCRU, NEOFICIALĂ.** Forță obligatorie are exclusiv textul polonez
> ([`GOVERNANCE.md`](../GOVERNANCE.md)). Această traducere a fost realizată automat, cu ajutorul unui
> model lingvistic, și **nu a fost verificată de un traducător autorizat**. În caz de
> neconcordanță între acest text și originalul polonez, prevalează originalul polonez.
>
> Ați găsit o greșeală de traducere? Deschideți un issue: <https://github.com/EXAEE/VRP/issues>
> Ramura `VCWROEU`, stare la 17 septembrie 2026.

Un proiect de constituție ai cărui autori nu sunt în stare să descrie propriul proces decizional nu merită încredere. Acest document îl descrie pe al nostru.

---

## Principiul fundamental

**Aplicăm față de noi înșine ceea ce cerem de la stat.**

Proiectul postulează 30 de zile de consultări, o amprentă legislativă publică și motivarea respingerii observațiilor. Facem exact același lucru la noi. Dacă vom începe să împingem modificări pe furiș, pentru că „este evident” — proiectul își pierde sensul, indiferent de calitatea textului.

---

## Criteriile de evaluare a propunerilor

Fiecare propunere de modificare în proiectul de constituție trece prin cinci întrebări. Răspunsul „nu” la oricare dintre ele este temei de respingere.

### 1. Testul caracterului executoriu
> Se poate stabili că norma a fost încălcată și are încălcarea un efect?

O normă de felul „autoritățile publice au grijă de binele comun” nu trece. Nu poate fi încălcată, deci nu poate fi pusă în executare, deci este un ornament.

Norma trece dacă răspunde la trei întrebări: **cine** trebuie să facă ceva, **până când** și **ce se întâmplă dacă nu face**.

### 2. Testul majorității ostile
> Funcționează norma și atunci când puterea este exercitată de cineva în care autorul normei nu are încredere?

Singurul test cu sens pentru o normă constituțională. O normă proiectată pornind de la presupunerea bunei-credințe a guvernanților nu este o normă constituțională, ci o dorință.

Practic: ia norma propusă și închipuie-ți că o aplică un guvern de care ți-e teamă. Dacă îi dă un instrument — refă-o.

### 3. Testul necesității constituționale
> Chiar trebuie ca aceasta să fie în constituție?

Constituția nu este un cod. Dacă chestiunea se poate rezolva prin lege și nu există riscul ca o majoritate să o strice prin lege — în lege.

În constituție intră ceea ce **trebuie să se afle în afara ajungerii unei majorități simple**.

**Testul negativ:** a stricat cineva aceasta printr-o lege în ultimii 20 de ani? Dacă da — argumentul pentru constituționalizare este puternic. Exemplu: modul de alegere a Consiliului Național al Magistraturii. Constituția din anul 1997 nu spunea cine alege membrii judecători. A fost de ajuns o lege ordinară din anul 2017. Este o lacună, nu o interpretare.

### 4. Testul efectelor secundare
> Ce mai permite această normă, în afară de ceea ce trebuia să permită?

Fiecare normă constituțională are aplicări pe care autorul nu le-a prevăzut. Propunerea trebuie să indice cel puțin o asemenea aplicare și să lămurească de ce este acceptabilă.

### 5. Testul coerenței
> Nu se bate norma cap în cap cu o altă normă a proiectului?

Concret: nu cumva creează o buclă de competențe (organul A depinde de B, B de C, C de A), nu cumva se exclud termenele, nu cumva duplică o normă existentă.

---

## Cine tranșează

Cinstit: **în etapa 0.x tranșează persoana care ține repozitoriul.** Nu există aici democrație, pentru că nu există încă o comunitate în care democrația ar avea sens. A pretinde altfel ar fi o înșelătorie.

Ce decurge de aici:

- **deciziile sunt motivate public** — respingerea unei propuneri primește un comentariu cu indicarea testului pe care l-a picat și a motivului;
- **discuția este publică și nu poate fi ștearsă** — issue-urile și comentariile rămân, inclusiv cele pierdute;
- **dezacordul se consemnează în text** — dacă cineva a formulat un argument serios împotriva soluției adoptate, acesta ajunge în `UZASADNIENIE.md`, la secțiunea „argumente contra”, și nu dispare.

**Pe termen lung** (de la versiunea 1.0, dacă proiectul apucă): deciziile de fond sunt luate de o echipă redacțională alcătuită din persoane cu o contribuție documentată, prin vot, cu proces-verbal public. Regulile vor fi adăugate atunci când va fi cine să fie adunat.

---

## Amprenta decizională

Pentru fiecare modificare adoptată rămâne:

| Elementul | Unde |
|---|---|
| cine a depus-o și când | issue |
| care au fost argumentele pentru și contra | comentariile de sub issue |
| de ce s-a adoptat această redactare | `UZASADNIENIE.md` |
| cine și când a introdus-o în text | istoricul git |
| în care versiune a apărut | tag + changelog |

Este aceeași amprentă legislativă pe care proiectul o cere de la stat în [art. 94i](KONSTYTUCJA.md).

---

## Conflictul de interese

Persoana care depune o propunere ce influențează situația sa profesională sau patrimonială **arată aceasta în sesizare**. Nu descalifică — judecătorul care propune o normă despre instanțe știe de obicei mai mult decât oricine altcineva. Dar trebuie să fie public.

---

## Ce nu tranșează acest proiect

Repozitoriul nu are mandat democratic. Nu poate și nu va tranșa disputele despre valori — despre avort, despre căsătorie, despre relațiile dintre stat și biserică, despre raportarea la trecut.

Ce facem în schimb: **descriem variantele**, fiecare cu o socoteală cinstită a consecințelor, inclusiv a celor incomode pentru autorul variantei. Alegerea aparține unui proces cu mandat adevărat — parlamentului, referendumului, adunării constituante.

O schiță care tranșează pe tăcute o dispută privitoare la concepția despre lume și o prezintă drept „soluție tehnică” este necinstită. Asemenea locuri sunt marcate în text cu 🔴.

---

## Cum se modifică acest document

Modificarea GOVERNANCE.md necesită un issue cu eticheta `governance`, 14 zile de discuție și o motivare. Pentru că altfel regulile jocului pot fi schimbate în timpul jocului — iar aceasta este exact patologia împotriva căreia a apărut acest proiect.
