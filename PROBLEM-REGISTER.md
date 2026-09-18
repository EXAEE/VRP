# Register of problems in Polish law

The diagnosis from which the draft constitution follows. Every problem is described in the same way:
**what is broken → evidence in figures or in sources → which provision of the draft is to fix it**.

Without this section the draft would be a collection of opinions. With it, an answer to countable phenomena.

> The figures on the stock of law come from the [ELI API of the Chancellery of the Sejm](https://api.sejm.gov.pl/eli),
> downloaded with the script [`tools/pobierz_ustawy.py`](tools/pobierz_ustawy.py) and counted
> by [`tools/generuj_mape.py`](tools/generuj_mape.py). As at: August 2026.
> Raw data: [`prawo/statystyki.json`](prawo/statystyki.json).
> **You can check every one of them yourself by running those two scripts.**

---

## List of problems

| # | Problem | Fixed by |
|---|---|---|
| [P-01](#p-01-inflation-of-law) | Inflation of law | art. 94a, 94f, 94g |
| [P-02](#p-02-law-bolted-on-not-written) | Law bolted on, not written | art. 94d, 94e |
| [P-03](#p-03-law-that-cannot-be-found) | Law that cannot be found | art. 61a, 94e |
| [P-04](#p-04-vacatio-legis-as-a-fiction) | Vacatio legis as a fiction | art. 94b |
| [P-05](#p-05-riders) | Legislative riders | art. 94c |
| [P-06](#p-06-sham-consultations) | Sham consultations | art. 94h, 94i |
| [P-07](#p-07-junk-in-the-system) | Junk in the system | art. 94g, 241 |
| [P-08](#p-08-a-constitutional-tribunal-open-to-capture) | A Constitutional Tribunal open to capture | art. 194, 195 |
| [P-09](#p-09-non-publication-of-judgments) | Non-publication of judgments | art. 88, 190 |
| [P-10](#p-10-the-national-council-of-the-judiciary-under-political-control) | The National Council of the Judiciary under political control | art. 187 |
| [P-11](#p-11-a-prosecution-service-fused-with-the-government) | A prosecution service fused with the government | art. 215a–215c |
| [P-12](#p-12-prerogative-as-an-instrument-of-blockade) | Prerogative as blockade | art. 144 para. 5–6 |
| [P-13](#p-13-the-power-of-pardon-without-limits) | The power of pardon without limits | art. 139 |
| [P-14](#p-14-the-state-of-extraordinary-measure-that-is-not-there) | The state of extraordinary measure that is not there | art. 228 para. 8, 234a |
| [P-15](#p-15-surveillance-without-oversight) | Surveillance without oversight | art. 49 |
| [P-16](#p-16-spending-outside-the-budget) | Spending outside the budget | art. 216, 219 |
| [P-17](#p-17-no-sanction-for-a-constitutional-delict) | No sanction for a constitutional delict | art. 189a, 199–201 |

---

## P-01. Inflation of law

**What is broken.** The State produces more law than anyone is able to read, let alone apply.

**Evidence.**

| Indicator | Value |
|---|---|
| Items promulgated in the Journal of Laws since 1918 | **97,667** |
| Acts remaining in force (all kinds) | **20,446** |
| Regulations remaining in force | **10,982** |
| Items in the Journal of Laws in 2024 | **1,984** |
| Items in the Journal of Laws in 2025 | **1,900** |
| Record year (2004) | **2,889** items |

According to [Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/) (Grant Thornton), in 2025 **12,470 pages** of new legal acts entered into force. That is a fall of 12% year on year and of 64% against 2023 — and in spite of that fall it is still a level at which reading the full annual legislative output is physically impossible.

The same report: **for every regulation repealed there are 25 new or amended provisions**.

**The 1997 Constitution** contains not a single provision limiting either the volume or the pace at which law is produced.

**The fix.** [`art. 94a`](CONSTITUTION.md) (principles of law-making, including stability and reversibility) • [`art. 94f`](CONSTITUTION.md) (balance of regulatory burdens — an annual, public reckoning: how much came in, how much went out, what it costs) • [`art. 94g`](CONSTITUTION.md) (a mandatory review of every statute once every 10 years).

---

## P-02. Law bolted on, not written

**What is broken.** Statutes are not written — successive layers are glued onto the existing ones until the text ceases to be readable without a commentary.

**Evidence.**

| Indicator | Value |
|---|---|
| Statutes remaining in force | **3,647** |
| → of which substantive statutes | **1,170** |
| → of which **purely amending statutes** | **2,477** |
| Ratio | **2.1 amending statutes per substantive statute** |

Two thirds of the legislation in force consists of acts that regulate nothing of themselves — they exist only in order to change something else.

**The fix.** [`art. 94d`](CONSTITUTION.md) (a ban on omnibus statutes without a common purpose; a separate vote where more than five statutes are amended; a duty to attach a consolidated text to the bill) • [`art. 94e`](CONSTITUTION.md) (a consolidated text within 14 days of every amendment, as the official text).

---

## P-03. Law that cannot be found

**What is broken.** Establishing which provision is in force on a given day and in what wording requires a paid legal information system or a lawyer. The citizen is under a duty to know law that the State does not make available in a usable form.

**Evidence.** In Poland a consolidated text is neither mandatory after every amendment nor subject to a deadline. With 2,477 amending statutes in force, this means that for a substantial part of the statutes the current wording has to be assembled by oneself out of several acts.

**The fix.** [`art. 61a`](CONSTITUTION.md) (**the right to intelligible law** — a new constitutional right: no one is obliged to buy access to the content of the law that binds him; protection of a person who has acted on information given by an organ) • [`art. 94e`](CONSTITUTION.md).

---

## P-04. Vacatio legis as a fiction

**What is broken.** Law enters into force before those it addresses have had time to learn of it.

**Evidence** ([Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/)):

| Indicator | Value |
|---|---|
| Average vacatio legis of economic statutes (2025) | **38 days** |
| Statutes entering into force immediately | **58%** |
| Regulations entering into force immediately | **52%** |

**The fix.** [`art. 94b`](CONSTITUTION.md): a minimum of **30 days** for every statute, **6 months** for levies and for new obligations of entrepreneurs, annual taxes — from the new year. Shortening only where life, health or safety is at risk, or where the statute does nothing but abolish obligations, by a separate vote and with reasons given in the text of the statute. A statute that breaches these time limits **produces no effects before they expire**.

---

## P-05. Riders

**What is broken.** A provision having nothing to do with the bill finds its way into the statute as an “amendment” at second reading — bypassing the first reading, consultation, impact assessment and the attention of the public.

**Evidence.** The Constitutional Tribunal has repeatedly held this practice to be a breach of procedure (the line of case-law on the “subject-matter scope of an amendment”), but the prohibition has neither constitutional rank nor a procedural sanction — the Marshal is under no duty to refuse to put a rider to the vote.

**The fix.** [`art. 94c`](CONSTITUTION.md): constitutionalisation of the prohibition + a duty of the Marshal to refuse + review of that refusal by the Constitutional Tribunal on the motion of 15 deputies + **a provision introduced as a rider is unconstitutional by reason of a procedural defect, irrespective of its content**.

---

## P-06. Sham consultations

**What is broken.** Public consultations are either skipped or conducted in such a way that they do not affect the content.

**Evidence** ([Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/)):

| Indicator | Value |
|---|---|
| Statutes passed by “bypass”, without consultation | **14%** |
| Bills with no record of consultation | **29%** |
| Bills in which the government did not respond to experts' comments | **46%** |

The bypass mechanism: a government bill introduced as a private members' bill, so as to evade the duty of consultation and of regulatory impact assessment.

**The fix.** [`art. 94h`](CONSTITUTION.md) (a minimum of 30 days of consultation, comments public from the first day, a duty to respond to every comment giving the reason for its rejection, breach = a procedural defect) • [`art. 94i`](CONSTITUTION.md) (**the legislative footprint**: who wrote the provision, who tabled it, a named signature under an amendment, all of it in open data).

---

## P-07. Junk in the system

**What is broken.** Statutes devoid of normative significance remain in force. No one repeals them, because no one is responsible for doing so.

**Evidence.** Among the substantive statutes in force:

- **80 statutes** are episodic, commemorative and one-off acts — on conferring a name on a university, on establishing a day, on completing the construction of a single water reservoir, on special arrangements for the duration of a single foreign visit
- **128 substantive statutes from before 1990** are still in force, among them **115 from the period of the Polish People's Republic** and **13 from the Second Polish Republic**
- the oldest in force: [the statute of 1920 on the acquisition of immovable property by foreigners](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19200310178)
- still in force are, among others, [the statute of 1932 on the Working Fund of the Agrarian Reform](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19320260236) and [the statute of 1935 on the charging of interest on arrears in State taxes](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19350220129)

The full list: [`prawo/dziedziny/epizodyczne.md`](prawo/dziedziny/epizodyczne.md).

**A note in fairness.** The age of a statute is not a defect — [the statute of 1933 on war graves and cemeteries](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19330390311) works and there is no reason to touch it. The problem is **the absence of any review mechanism at all**: no one ever checks whether an act still regulates anything.

**The fix.** [`art. 94g`](CONSTITUTION.md) (mandatory expiry of episodic statutes after a maximum of 5 years; a review of every statute every 10 years with a public conclusion: keep / amend / repeal) • [`art. 241`](CONSTITUTION.md) (a one-off clean-up: within 12 months a bill repealing acts without normative significance, within 60 months a review of the entire stock).

---

## P-08. A Constitutional Tribunal open to capture

**What is broken.** The entire bench of the Constitutional Tribunal is elected by one chamber of parliament by an ordinary majority. One term of office with a majority in the Sejm is enough to fill the tribunal with people of one camp — and afterwards there is no organ that could correct it.

**Evidence.**

- **8 October 2015** — the Sejm of the VII term elected 5 judges, including 2 to posts falling vacant only in the following term
- **2 December 2015** — the Sejm of the VIII term elected 5 further persons, including 3 to posts already filled
- the President refused to receive the oath of office from the judges elected in October
- **7 May 2021** — the ECtHR in **Xero Flor w Polsce sp. z o.o. v. Poland** (application 4907/18) held that a bench of the Constitutional Tribunal including a person elected to an already filled post **is not a tribunal established by law** within the meaning of art. 6 ECHR ([Commissioner for Human Rights](https://bip.brpo.gov.pl/pl/content/etpcz-7-maja-sprawa-Xero-Flor-sposob-dzialania-polskiego-trybunalu-konstytucyjnego), [FWS](https://forumfws.eu/aktualnosci/2021/05/07/case-xero-flor/))
- the judgment has not been executed to this day ([HFPC](https://hfhr.pl/aktualnosci/polskie-wladze-nie-wykonaly-wyroku-europejskiego-trybunalu-praw-czlowieka-o-wadliwym-skladzie))
- the position in 2026: adjudicative paralysis and a dispute over the judges' oath of office ([rp.pl analysis](https://www.rp.pl/sady-i-trybunaly/art43984081-anatomia-paralizu-piec-osi-kryzysu-ktory-niszczy-trybunal-konstytucyjny-analiza))

The 1997 Constitution provides for **no** safeguard whatever: neither a qualified majority, nor rotation, nor a sanction for election to an occupied post, nor a mechanism for the event of a refusal to receive the oath of office.

**The fix.** [`art. 194`](CONSTITUTION.md):

- election by a **3/5 majority** — no single majority will fill the tribunal on its own
- **rotation of 1/3 of the bench every 3 years** — one parliamentary term will not replace the whole tribunal
- a term of office of **9 years, without re-election** — a judge does not seek a second term from those whose decisions he reviews
- candidates are put forward by **judicial and academic bodies and the professional self-governing bodies of lawyers**, not by parliamentary caucuses; a public hearing
- **the anti-blocking mechanism**: if the Sejm does not elect within 60 days, the General Assembly of Judges of the Supreme Court elects
- **an election to an occupied post is invalid by operation of law** — the end of the dispute over the “doubles” at the constitutional level
- **a cooling-off period of 4 years** for deputies, senators and members of the government
- [`art. 144 para. 6 point 2`](CONSTITUTION.md): no oath of office within 7 days = the oath is taken by operation of law
- [`art. 195`](CONSTITUTION.md): **benches drawn by lot** and hearing dates in order of filing — the end of bench-picking and of freezing inconvenient cases

---

## P-09. Non-publication of judgments

**What is broken.** A judgment of the Constitutional Tribunal, in order to produce effects, has to be promulgated — and promulgation in fact depended on a decision of the government.

**Evidence.** Judgments withheld by the government in 2016, published only on **5 June 2018**:

| Judgment (Constitutional Tribunal) | Date given | Date published | Delay |
|---|---|---|---|
| K 47/15 | 9 March 2016 | 5 June 2018 | 27 months |
| K 39/16 | 11 August 2016 | 5 June 2018 | 22 months |
| K 44/16 | 7 November 2016 | 5 June 2018 | 19 months |

The 1997 Constitution says that rulings “shall be required to be immediately published” — with no time limit, no substitute organ, no sanction and no consequence in the event of non-compliance.

**The fix.** [`art. 190 para. 2`](CONSTITUTION.md) and [`art. 88 para. 3–4`](CONSTITUTION.md): promulgation **by operation of law within 3 days**, without anyone's consent; an act not promulgated within the time limit **is deemed to have been promulgated**; delay is a constitutional delict; a substitute organ publishes the text.

---

## P-10. The National Council of the Judiciary under political control

**What is broken.** Since 2018 the judicial component of the National Council of the Judiciary has been elected by the Sejm, not by judges. The body meant to guard the independence of the courts is filled by those from whom it is to protect them.

**Evidence.**

- the ECtHR: [Reczkowicz v. Poland](https://hudoc.echr.coe.int/) (2021) — the Disciplinary Chamber of the Supreme Court was not a tribunal established by law; [Dolińska-Ficek and Ozimek v. Poland](https://hudoc.echr.coe.int/fre?i=001-222357) (2021) — the same as regards the Chamber of Extraordinary Control
- the CJEU (2026): a national court **must have the possibility of examining** the propriety of a judge's appointment, even where national law prohibits it; at the same time, appointment by the new National Council of the Judiciary **is not automatically disqualifying** — an individual, overall assessment is necessary ([HFPC](https://hfhr.pl/aktualnosci/tsue-o-neosedziach), [rp.pl](https://www.rp.pl/sady-i-trybunaly/art44023141-status-neosedziow-przelomowy-wyrok-tsue), [Ministry of Justice](https://www.gov.pl/web/sprawiedliwosc/wyrok-tsue-potwierdzenie-systemowego-problemu-wadliwych-powolan-sedziowskich-w-polsce))
- the remedial statute concerning the National Council of the Judiciary was called into question by the Constitutional Tribunal ([rp.pl](https://www.rp.pl/sady-i-trybunaly/art43369881-reforma-krs-niezgodna-z-konstytucja-trybunal-konstytucyjny-zakwestionowal-ustawe-adam-bodnara)) — the loop closes: a captured tribunal blocks the repair of a body that has itself been captured

**The key observation.** The change of 2017 was possible **by an ordinary statute**, because art. 187 of the Constitution does not say **who** elects the judicial members of the Council. That is a gap, not an interpretation.

**The fix.** [`art. 187`](CONSTITUTION.md): 15 judges elected **by judges** in direct and secret elections, with representation of all kinds and levels of court • judges constitute a **constitutionally guaranteed majority** of the membership, which a statute may not alter • **an individual term of office**, not shortenable by statute • the chairman may not be a politician • a resolution presenting a candidate requires reasons and is subject to challenge before the Supreme Administrative Court.

---

## P-11. A prosecution service fused with the government

**What is broken.** The Prosecutor General is at the same time the Minister of Justice — an active politician directs criminal prosecution and may issue instructions in individual cases.

**Evidence.** The 1997 Constitution **does not mention the prosecution service at all**. Its organisation is regulated by an ordinary statute, so every majority can rearrange it at will — which has happened twice (separation of the offices in 2010, re-merger in 2016).

**The fix.** [`art. 215a–215c`](CONSTITUTION.md): constitutionalisation of the prosecution service • **an absolute ban on combining the office of Prosecutor General with a political function** • election by **3/5 of the Sejm** with the consent of the Senate, a term of office of **6 years**, without re-election, a cooling-off period of 4 years • dismissal only by a 3/5 majority or by a judgment of the Tribunal of State • **a ban on political instructions in individual cases**; an instruction as to the manner of closing a case only in writing, with reasons, **placed on the file** • allocation of cases according to public criteria, withdrawal of a case with reasons placed on the file • the Prosecutor General is answerable before the Tribunal of State ([`art. 198`](CONSTITUTION.md)).

---

## P-12. Prerogative as an instrument of blockade

**What is broken.** The President treats “prerogative” as a right of indefinite refusal: not appointing judges put forward by the National Council of the Judiciary, not receiving the oath of office from judges of the Constitutional Tribunal, not filling posts. No time limit = no duty.

**Evidence.** The refusal to receive the oath of office from three judges of the Constitutional Tribunal elected on 8 October 2015. The Constitution provides for neither a time limit nor a consequence of inaction — while art. 126 (“shall ensure observance of the Constitution”) is sometimes invoked as a self-standing basis for refusal.

**The fix.** [`art. 126 para. 4`](CONSTITUTION.md) (ensuring observance of the Constitution **is not a self-standing basis of competence**) • [`art. 144 para. 5–6`](CONSTITUTION.md) (a prerogative is **a form of exercising** a competence, not a right to refuse; hard time limits: **30 days** to appoint a judge, **7 days** to receive the oath of office; lapse without effect = the effect follows by operation of law; refusal only in writing, with reasons, subject to review by the Supreme Administrative Court) • [`art. 7 para. 2–3`](CONSTITUTION.md) and [`art. 189a`](CONSTITUTION.md) (a complaint of constitutional inaction).

---

## P-13. The power of pardon without limits

**What is broken.** The power of pardon was applied to persons convicted **non-finally**, breaking off proceedings that were still pending. The Supreme Court held this inadmissible, the Constitutional Tribunal ruled to the contrary — and the dispute has remained unresolved.

**The fix.** [`art. 139`](CONSTITUTION.md): pardon **only for persons finally convicted**, a premature pardon **ineffective** • mandatory **reasons**, an opinion of the court and a position of the Prosecutor General, all of it public • **exclusion** of offences committed in connection with the holding of public office and of convictions by the Tribunal of State.

---

## P-14. The state of extraordinary measure that is not there

**What is broken.** In 2020 the furthest-reaching restrictions of liberty since 1989 were introduced — a ban on movement, the closure of economic activity, a ban on assemblies — **without declaring a state of extraordinary measure**, by regulations, without the statutory basis required by art. 31 para. 3, without compensation and without the postponement of elections provided for in art. 228 para. 7.

**Why it worked.** The Constitution provides for **no sanction whatever** for the actual application of extraordinary measures without a formal state of extraordinary measure. It paid not to declare a state of natural disaster.

**The fix.** [`art. 228 para. 8`](CONSTITUTION.md) (applying measures proper to a state of extraordinary measure without declaring one = **a constitutional delict**) • [`art. 228 para. 9`](CONSTITUTION.md) (mandatory review by the Constitutional Tribunal **of its own motion** within 30 days and repeated every 90 days) • [`art. 234a`](CONSTITUTION.md) (an epidemic threat requiring deeper restrictions = a ground for a state of natural disaster; outside it, restrictions only by statute, for a maximum of 90 days; **compensation** for damage from restrictions introduced in breach of these principles) • [`art. 233 para. 4`](CONSTITUTION.md) (every restriction lapses by operation of law together with the state).

---

## P-15. Surveillance without oversight

**What is broken.** The services obtain telecommunications and internet data without prior judicial consent and without any duty to inform the person — ever, not even after the case has ended. A person placed under surveillance without grounds has no way of learning of it, and so has nothing to challenge.

**The fix.** [`art. 49`](CONSTITUTION.md): **prior judicial consent** for every covert acquisition of information about a person; in cases that admit of no delay, subsequent consent within 5 days, its absence = ineffectiveness and a duty to destroy the material • **a duty to inform the person** once the reasons for secrecy have ceased, at the latest after 5 years, and a right of complaint to a court • **an annual public report to the Sejm** on the number of, and the grounds for, all such operations, broken down by service.

---

## P-16. Spending outside the budget

**What is broken.** A significant part of public spending passes through funds outside the State budget (among others at BGK), which are not subject to parliamentary control when the budget is passed and do not count towards the constitutional debt limit under art. 216 para. 5. The 3/5 of GDP limit is formally in force, while in fact it can be circumvented by the choice of legal form.

**The fix.** [`art. 216 para. 6–7`](CONSTITUTION.md) (public debt includes the liabilities of **all** entities guaranteed by the State Treasury or repaid from public funds, **irrespective of legal form**; creating spending mechanisms outside parliamentary control is **inadmissible**) • [`art. 219 para. 3`](CONSTITUTION.md) (the draft budget covers **all** public revenue and expenditure together with the plans of funds and agencies and with contingent liabilities).

---

## P-17. No sanction for a constitutional delict

**What is broken.** The Tribunal of State exists but in practice does not work. A motion has to pass through the Committee on Constitutional Accountability, which may hold it indefinitely, and the decision is taken by the majority in the Sejm — that is, usually the same majority from which the person covered by the motion comes. A breach of the Constitution by an organ of the State has no real consequence.

**The fix.** [`art. 189a`](CONSTITUTION.md) (**a complaint of constitutional inaction**: the Constitutional Tribunal finds that a duty has not been performed, sets a time limit of up to 30 days, and lapse without effect produces the consequences specified in the Constitution or constitutes a basis for responsibility before the Tribunal of State) • [`art. 199–201`](CONSTITUTION.md) (a motion of **1/5 of the deputies**; the Committee has **6 months**, after which the motion goes before the chamber by operation of law; **limitation does not run** while the office is held) • [`art. 145 para. 3`](CONSTITUTION.md) (the Tribunal of State rules on the President within 6 months).

---

## What is not here

In honesty: this register **is not complete** and is not neutral.

- It does not cover problems that cannot be solved at the level of a constitution (excessive length of proceedings, the quality of personnel, the financing of the courts, legal culture).
- The selection of problems reflects a particular diagnosis: that the main disease of the Polish system of government is **the susceptibility of institutions to capture by a one-off majority**. A different diagnosis can be made.
- The figures on the stock of law are hard and verifiable. The assessment of **what follows from them** is not.

Is a problem missing? [Open an issue](.github/ISSUE_TEMPLATE/problem-in-the-law.yml) or use the [report template](templates/problem-report.md).

---

## Sources

- [the ELI API of the Chancellery of the Sejm](https://api.sejm.gov.pl/eli) — the stock and status of legal acts
- [ISAP — Internetowy System Aktów Prawnych](https://isap.sejm.gov.pl) — texts of the acts
- Grant Thornton, [Barometr Prawa 2026](https://ungc.org.pl/mniej-ale-czy-lepiej-przyrost-nowych-przepisow-w-polsce-wyraznie-hamuje-wynika-z-raport-bartometr-prawa-2026/) — the quality and volume of legislation
- Grant Thornton, [Barometr Prawa 2025](https://grantthornton.pl/publikacja/barometr-prawa-edycja-11/)
- [The crisis over the Constitutional Tribunal — a timeline](https://pl.wikipedia.org/wiki/Kryzys_wok%C3%B3%C5%82_Trybuna%C5%82u_Konstytucyjnego_w_Polsce)
- [Xero Flor w Polsce sp. z o.o. v. Poland — commentary of the Commissioner for Human Rights](https://bip.brpo.gov.pl/pl/content/etpcz-7-maja-sprawa-Xero-Flor-sposob-dzialania-polskiego-trybunalu-konstytucyjnego)
- [HFPC — non-execution of the Xero Flor judgment](https://hfhr.pl/aktualnosci/polskie-wladze-nie-wykonaly-wyroku-europejskiego-trybunalu-praw-czlowieka-o-wadliwym-skladzie)
- [HFPC — the CJEU judgment on the status of judges appointed by the new National Council of the Judiciary](https://hfhr.pl/aktualnosci/tsue-o-neosedziach)
- [Rzeczpospolita — the anatomy of the Constitutional Tribunal's paralysis](https://www.rp.pl/sady-i-trybunaly/art43984081-anatomia-paralizu-piec-osi-kryzysu-ktory-niszczy-trybunal-konstytucyjny-analiza)
