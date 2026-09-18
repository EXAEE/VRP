# The V RP draft — a civic Constitution of the Republic of Poland

An open civic draft of a new Constitution for Poland, with a **machine-built map of every
statute in force** and the tools to propose changes to either.

> **Status: version 0.1, first draft.** Nothing here is settled. This project has no
> political backing, represents no party, and has been adopted by nobody. It is a place to
> start an argument from, not the end of one.

---

## Language

**English is the binding text of this repository.** Polish, Ukrainian, Belarusian and
Romanian are translations and have the same status as one another; where any of them
diverges from the English, the English prevails.

That was not always so. Until version 0.1 the binding text was Polish and everything else
was a translation of it. The change was made when the four-state draft in
[`commonwealth/`](commonwealth/) made English its authentic language, and keeping two
regimes in one repository would have meant that "binding" meant different things on
different pages.

It has a cost worth stating plainly: **this is a draft constitution for Poland, and its
binding text is not in Polish.** The Polish version is a translation like the others. If
that is the wrong call, it is the kind of wrong call that should be argued about in an
issue rather than discovered later in a footnote.

| Language | Directory | Constitution | Rationale | Problem register |
|---|---|---|---|---|
| 🇬🇧 **English** *(binding)* | — | [CONSTITUTION.md](CONSTITUTION.md) | [RATIONALE.md](RATIONALE.md) | [PROBLEM-REGISTER.md](PROBLEM-REGISTER.md) |
| 🇵🇱 Polski | [`pl/`](pl/) | [Konstytucja](pl/CONSTITUTION.md) | [Uzasadnienie](pl/RATIONALE.md) | [Rejestr problemów](pl/PROBLEM-REGISTER.md) |
| 🇺🇦 Українська | [`uk/`](uk/) | [Конституція](uk/CONSTITUTION.md) | [Обґрунтування](uk/RATIONALE.md) | [Реєстр проблем](uk/PROBLEM-REGISTER.md) |
| 🇧🇾 Беларуская | [`be/`](be/) | [Канстытуцыя](be/CONSTITUTION.md) | [Абгрунтаванне](be/RATIONALE.md) | [Рэестр праблем](be/PROBLEM-REGISTER.md) |
| 🇲🇩 Română (MD) | [`ro-MD/`](ro-MD/) | [Constituția](ro-MD/CONSTITUTION.md) | [Justificarea](ro-MD/RATIONALE.md) | [Registrul problemelor](ro-MD/PROBLEM-REGISTER.md) |

Each language directory also holds `README.md`, `GOVERNANCE.md`, `CONTRIBUTING.md`,
`VCWROEU.md`, `COMPARISON.md` and the full set of submission templates.

**No translation here has been checked by a sworn translator.** They were produced with a
language model and verified mechanically — article counts, source markers, and a digit-by-digit
comparison against the original that catches a dropped article or a renumbered
cross-reference, but cannot catch a wrong word. Review by native speakers is needed and
welcome; open an [issue](https://github.com/EXAEE/VRP/issues).

Two things stay Polish on purpose. **[`prawo/MAPA-PRAWA.md`](prawo/MAPA-PRAWA.md)** lists
3,647 Polish statutes by their official titles — translating the title of an act would make
it impossible to find the act. And the directory names `prawo/` and the Polish case
signatures (`K 47/15`, `Dz.U. 1997 nr 78 poz. 483`) are how these things are cited
everywhere they can be looked up. That is a decision, not an oversight.

Why the directory is called `ro-MD` and not "Moldovan": since 2023 the state language of the
Republic of Moldova is, by its own statute and by a ruling of its Constitutional Court,
**limba română**. Details and citations: [`VCWROEU.md`](VCWROEU.md).

---

## 🏛️ The Fifth Commonwealth — one constitution for four states

A separate document, **draft 0.2**: the constitutions of Poland, Ukraine, Belarus and
Moldova, together with the civic draft in this repository, **merged into a single text** of
a parliamentary federation. 240 articles in 14 Titles, each carrying a marker naming its
source.

| | |
|---|---|
| **Directory** | [`commonwealth/`](commonwealth/) |
| **Binding text** | [English](commonwealth/CONSTITUTION.md) — as Art. 240(5) of the draft itself provides |
| **Rationale** | [RATIONALE.md](commonwealth/RATIONALE.md) |
| **Defects still open** | [DEFECTS.md](commonwealth/DEFECTS.md) |
| **Translations** | [🇵🇱](commonwealth/pl/CONSTITUTION.md) · [🇺🇦](commonwealth/uk/CONSTITUTION.md) · [🇧🇾](commonwealth/be/CONSTITUTION.md) · [🇲🇩](commonwealth/ro-MD/CONSTITUTION.md) |

**It is not a new version of the Polish draft.** [`CONSTITUTION.md`](CONSTITUTION.md) remains
what it was — a draft constitution **for Poland**, at version 0.1. It is one of the five
sources of that other text and is not superseded by it. The number 0.2 means "the second
artefact in this line of work", not "the successor".

From Belarus the Commonwealth draft takes **procedure only** — the obligatory judicial
reference to the Constitutional Court, preventive review before signature, the right to
address organs of state in one's own language. A state ideology, the death penalty, immunity
for a former head of state and an organ standing above the parliament are **named, article by
article, as excluded** (Art. 225(2) and the rationale). Saying nothing there would have been
the dishonest option.

The draft **names in Art. 239 four obstacles that no wording can remove**: Moldova's
permanent neutrality, Gagauzia's Law 344/1994, Ukraine's bar on constitutional amendment
under martial law, and the Belarusian provisions that would have to go first.

> The heaviest defect in draft 0.2 — found by a translator, not by the author: **Art. 56
> gives everyone the right to apply to a Commissioner for Rights that no Title of that
> constitution creates.** Full list: [DEFECTS.md](commonwealth/DEFECTS.md).

---

## What is here

| File | What it contains |
|---|---|
| [**CONSTITUTION.md**](CONSTITUTION.md) | The draft. 13 chapters; every article marked against the 1997 text |
| [**PROBLEM-REGISTER.md**](PROBLEM-REGISTER.md) | 17 countable pathologies of current law — with figures, sources, and the provision that fixes each |
| [**RATIONALE.md**](RATIONALE.md) | Why each change reads as it does. Also: what is disputed, and what the options are |
| [**prawo/MAPA-PRAWA.md**](prawo/MAPA-PRAWA.md) | All **3,647 statutes in force**, with links to ISAP and to the official texts |
| [**prawo/COMPARISON.md**](prawo/COMPARISON.md) | The stock of law in Poland, Ukraine, Belarus and Moldova, side by side |
| [**CONTRIBUTING.md**](CONTRIBUTING.md) | How to propose a change — step by step, including if you are not a lawyer and do not know git |
| [**GOVERNANCE.md**](GOVERNANCE.md) | How decisions are made. Who settles a dispute, and on what basis |
| [**templates/**](templates) | Ready forms: amendment proposal, regulatory impact assessment, report of a conflict of laws |
| [**tools/**](tools) | Scripts that fetch and process data from the Sejm's API |

---

## The scale of the problem, in one table

Fetched from the [Sejm Chancellery's ELI API](https://api.sejm.gov.pl/eli), as at August 2026:

| | |
|---|---:|
| Items published in the Journal of Laws since 1918 | **97,667** |
| Acts remaining in force | **20,446** |
| Statutes in force | **3,647** |
| → of which substantive statutes | **1,170** |
| → of which **amending statutes only** | **2,477** |
| Regulations in force | **10,982** |
| Substantive statutes from before 1990 still in force | **128** |

**For every substantive statute there are 2.1 amending statutes in force.**
Law in Poland is not written; it is bolted onto what is there until it stops being legible.

Check it yourself:
```bash
python3 tools/pobierz_ustawy.py    # ~2 min
python3 tools/generuj_mape.py
```

---

## What version 0.1 proposes

The **"repair 1997"** option — the parliamentary-cabinet system stays; hard safeguards arrive:

1. **Institutions resistant to capture.** A Constitutional Tribunal elected by a three-fifths
   majority, one third of the bench rotating every 3 years, a 9-year term with no re-election.
   One parliamentary majority cannot staff the Tribunal.
2. **The National Council of the Judiciary returns to the judges.** Its 15 judicial members
   elected by judges, in direct elections, with a constitutionally guaranteed majority on the
   Council.
3. **The prosecution service cut off from politics.** Constitutionalised; an absolute bar on
   the Prosecutor General holding any political office; no instructions in individual cases.
4. **The end of "prerogative as a blockade".** Hard deadlines for appointing a judge (30 days)
   and for receiving the oath of office (7 days). Expiry without action means the effect
   follows by operation of law.
5. **Publication by operation of law.** A Tribunal judgment and every normative act are
   published within 3 days, with nobody's consent required. What is not published in time is
   deemed published.
6. **Constitutional discipline in law-making** — a new Chapter III: minimum vacatio legis, a
   ban on riders, a ban on omnibus statutes, mandatory consolidated texts, a legislative
   footprint, a review of every statute every 10 years, a balance of regulatory burden.
7. **A new right: the right to law one can understand** (Art. 61a). Nobody should have to buy
   access to the content of the law that binds them.

Full reasoning: [RATIONALE.md](RATIONALE.md).

---

## What this project does not do

Stated plainly, so there is no misunderstanding:

- **It does not settle questions of worldview.** Art. 18 is carried over unchanged not because
  that is a resolution, but because the draft has no mandate to resolve it for the
  participants. The options are described; the choice belongs to the discussion.
- **It has no answer on the "neo-judges".** Art. 239 is an outline and an open point. Every
  option carries a serious cost — set out in the rationale.
- **It is not complete.** Articles carried over unchanged are marked collectively in version
  0.1, not written out. That is a task for 0.2.
- **It has no legal backing.** The draft was written as a starting point. It needs review by
  constitutional lawyers, legislative drafters and practitioners. If you are one of those —
  [this way](CONTRIBUTING.md).

---

## How to take part

You do not need to know git, and you do not need to be a lawyer.

| I want to… | Do this |
|---|---|
| propose a change to an article | [open a "Change proposal" issue](../../issues/new?template=change-proposal.yml) |
| report a pathology of current law | ["Problem in the law" issue](../../issues/new?template=problem-in-the-law.yml) |
| point to a conflict between statutes | ["Conflict of laws" issue](../../issues/new?template=conflict-of-laws.yml) |
| fix an error in the map of the law | ["Error in the map" issue](../../issues/new?template=map-error.yml) |
| report a translation error | ["Translation error" issue](../../issues/new?template=translation-error.yml) |
| just discuss | [Discussions](../../discussions) |
| bring finished text | [pull request](CONTRIBUTING.md) |

Rules of discussion, the criteria a proposal is assessed against, and how disputes are
settled: [GOVERNANCE.md](GOVERNANCE.md#criteria-for-assessing-proposals).

---

## Sources of data

- [ELI API of the Sejm Chancellery](https://api.sejm.gov.pl/eli) — the stock and status of every act in the Journal of Laws
- [ISAP](https://isap.sejm.gov.pl) — the texts of the acts
- [Constitution of the Republic of Poland of 2 April 1997](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970780483) — Dz.U. 1997 nr 78 poz. 483
- Grant Thornton, [Barometr Prawa](https://grantthornton.pl/publikacja/barometr-prawa-edycja-11/) — the quality of legislation

## Licence

Content: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Code in `tools/`: MIT.
Use it, change it, argue with it.
