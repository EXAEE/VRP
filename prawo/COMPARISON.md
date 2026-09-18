# The law of four states in numbers

A comparison of the stock of law in Poland, Ukraine, Belarus and Moldova — from
the same questions, but **not from the same data**, because the four states
count their law by four different methods.

Raw data: [`statystyki.json`](statystyki.json) (PL), [`statystyki-ua.json`](statystyki-ua.json),
[`statystyki-by.json`](statystyki-by.json), [`statystyki-md.json`](statystyki-md.json).
Each file contains a separate `zastrzezenia` and `brak_danych` section.

---

## Before you look at the table

**These numbers are not directly comparable, and no one should pretend they
are.** This is not a caveat for form's sake — it is the main conclusion of
this comparison.

| State | What the register actually counts |
|---|---|
| **Poland** | Full qualification: every act has an established status "in force / repealed". The ELI API of the Chancellery of the Sejm states this outright. |
| **Ukraine** | Only part of the database has a status. **43% of records (125,852) have an "undetermined" state.** The number "in force" is therefore a lower bound, not a result. |
| **Belarus** | The register **does not publish at all** the number of acts in force. What is available are counts of documents in the data banks — together with repealed ones. |
| **Moldova** | The register **does not have a category "in force".** The status filter is broken: a query for repealed acts returns the same result as a query with no filter. |

Three of the four states cannot answer the question "how much law is in force
here". That fact alone says something about the state of these legal
systems — and is the first argument for what [`../PROBLEM-REGISTER.md`](../PROBLEM-REGISTER.md)
says: **law that cannot be counted cannot be known, either.**

---

## What can be compared

Three things hold up under comparison, because they mean the same thing
everywhere.

### Statutes in force

| State | Statutes in force | Source |
|---|---:|---|
| Poland | **3,647** (of which 1,170 substantive and 2,477 amending) | ELI API |
| Ukraine | **6,806** | zakon.rada.gov.ua |
| Belarus | no data *(2,488 codes and statutes **registered** since 1999, as of 29.12.2018)* | pravo.by |
| Moldova | no data *(6,622 statutes **in the register since 1989**, of which 321 are marked as repealed — an incomplete marker)* | legis.md |

Poland is the only one of the four states that separates **substantive**
statutes from **amending** ones. This distinction matters here: of the 3,647
Polish statutes in force, **two-thirds are statutes that only amend other
statutes**. None of the other three registers even allows this question to be
asked.

### Codes in force

| State | Codes | Note |
|---|---:|---|
| Poland | — | Polish law does not maintain a separate "code" category in the register |
| Ukraine | **24** "Кодекс України" + 49 other codes | given outright by the register |
| Belarus | **26** | worked out from the list "Действующие кодексы" |
| Moldova | no data *(43 entries in the register, including Soviet-era codes and Tax Code titles counted separately)* | — |

### The constitution: age and number of amendments

| State | Adopted | Amendments | Last amendment |
|---|---|---:|---|
| Poland | 2 April 1997 | 2 | 2009 |
| Ukraine | 28 June 1996 | **9 editions** | in force since 1.01.2020 |
| Belarus | 15 March 1994 | **3 referendums** (1996, 2004, 2022) | 2022 |
| Moldova | 29 July 1994 | **16 amending acts** (14 statutes + 2 Tribunal rulings), 13 editions | 2024 |

The Polish constitution is the **youngest and least often amended** of the
four. The V RP draft argues that this is not a merit in itself: the 1997
constitution did not fail because its principles were bad, but because it
**assumed good faith** on the part of the actors instead of setting down
deadlines and consequences. Argument: [`../RATIONALE.md`](../RATIONALE.md).

---

## The stream of new law

Here the comparison is even weaker, because each state publishes something
different, and in a different place. The numbers are given together with WHAT
they count.

| State | 2024 | 2025 | What this counts |
|---|---:|---:|---|
| Poland | 1,984 | 1,900 | items in the Journal of Laws (statutes + regulations + official acts) |
| Ukraine | 7,611 | 7,931 | **all** documents in the VRU database, all issuers and ranks |
| Ukraine — statutes only | 226 | 188 | the type "Закон" in the register |
| Belarus | no data | no data | the register does not publish annual aggregates |
| Belarus — statutes by session | 31 *(session I 2024)* | 64 *(session II 2024–2025)* | **session periods, not years** |
| Moldova | 2,874 | 2,830 | items in the Monitorul Oficial, Parts I–III |

**Two traps in this table.** The Ukrainian 7,611 is not six times the Polish
1,984 — it is a different unit: documents from every organ in one database
against items from a single promulgator. The Moldovan 2,874 includes Part III
of the Monitorul Oficial, i.e. departmental acts that in Poland go to the
Monitor Polski and the official journals of ministers, not to the Journal of
Laws.

---

## Data availability — a separate finding of this comparison

How hard these numbers were to obtain says more about the states than the
numbers themselves do.

| State | Public API | Statistics page | Access from abroad |
|---|---|---|---|
| Poland | **yes** — [ELI API](https://api.sejm.gov.pl/eli), open, documented | yes | unobstructed |
| Ukraine | open data at [data.rada.gov.ua](https://data.rada.gov.ua) | **yes** — the register has its own statistics pages | unobstructed |
| Belarus | **no** | **no** | **blocked** — pravo.by returns HTTP 403, etalonline.by does not respond |
| Moldova | **no** (only unstable, session-based AJAX endpoints) | **no** — the only counter is the result of a specific query | behind Cloudflare; full Monitorul Oficial PDFs are **paid** (the amount is not confirmed by any of the data files here) |

The Belarusian numbers in this comparison come from the **web archive** and
from official parliamentary PDFs, because the register cannot be read from
outside the country. The Moldovan numbers come from the search-tool counter,
via a browser, because automated reading is blocked.

**Two of the four states make it hard to count their own law.** One of them
also charges money for access to the official journal.

---

## What this comparison does NOT say

- **It does not say which state has "too much law".** The mere number of acts
  is not a measure of quality or excess — a two-article statute counts the
  same as a code.
- **It does not compare content.** This is a comparison of stock, not an
  assessment of solutions.
- **It does not cover acts of local law**, beyond what the registers
  themselves include in their counters. Belarus keeps a separate data bank of
  acts of local organs; Poland, Ukraine and Moldova count them differently, or
  not at all. An earlier version of this section gave a figure for the Belarusian
  bank which none of the data files below supports, so the figure has been
  removed rather than left standing.
- **It is not current beyond the next reading.** Three of the four JSON files
  carry a `stan_na` field, all reading 2026-09-17. The Polish file carries none —
  its figures were read from the Sejm's ELI API in August 2026, and the missing
  field is a gap in the data, not a decision.
- **The Belarusian constitution row is contested by its own source.** The
  official text names three referendums; the ЭТАЛОН database does not separate a
  1996 edition and shows instead an amending statute of 2021 that no header
  mentions. The table gives the official count; `statystyki-by.json` records the
  discrepancy in its `rozbieznosc` field.

---

*As of 17 September 2026. Methodology and caveats for each number — in the
JSON files next to this document.*
