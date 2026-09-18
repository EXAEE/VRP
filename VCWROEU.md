# VCWROEU — about this branch

**The Fifth Commonwealth Republic** *(Vth Commonwealth Republic of the EU)* — a concept
of a digital community of Poland, Ukraine, Belarus and Moldova, open for discussion.

This branch does not change a single provision of the draft constitution. It does one
thing: **it makes it available in four languages** and places beside it the numbers
on the law of four states.

---

## What this branch IS

1. **A full translation of the draft** into Ukrainian, Belarusian and Romanian
   (the Republic of Moldova variant) — the constitution, the rationale, the problem register,
   the project documents and the submission templates. Together about 20,300 words per language.
2. **A comparison of the stock of law** of the four states: [`prawo/COMPARISON.md`](prawo/COMPARISON.md)
   plus raw data in the files `prawo/statystyki-*.json`.
3. **An invitation to a conversation** for people who do not read Polish.

## What this branch is NOT

This has to be said plainly, because the name sounds more serious than it is.

- **This is not a legal act.** Neither one in force, nor one drafted by
  any state. It is a civic text in a public repository.
- **Nobody here represents any of the four states** or their citizens.
  There is no mandate, institution, party or government behind it.
- **This is not a proposal to abolish anyone's statehood.** The draft
  constitution described in this file concerns **the Republic of Poland** and it
  alone. A common constitutional text of the four states was written later, in the
  `fifth-commonwealth` branch — see the note at the end of this file — and it too
  abolishes no statehood: its own Art. 228(5) says so in terms.
- **The translations are not binding.** Every file begins with a note to that effect.
  When this branch was written the binding text was the Polish one; it is now the
  English one, and Polish is a translation like the rest. The translations were made by
  machine, with the help of a language model, without verification by a sworn translator.

---

## What stands in the way — a list that cannot be skipped

A document that describes an idea without the obstacles is a leaflet, not a document.

**Belarus is not in the European Union or in NATO** and is not a candidate for
either of those organisations. Since 2020 it has been covered by EU sanctions, and its authorities
are not recognised by the Union as democratically elected. Every construction
including Belarus as a member of the EU and NATO is today a hypothesis about a change of
regime in Minsk, and not a legal proposal.

**Ukraine and Moldova are candidates for the EU**, not members. Ukraine is not
a member of NATO. The dates of accession are not settled.

**The EU treaties do not provide for a category of "digital state"** or for membership
of an entity formed from the merger of a member state and non-member states.
Merging states is not a matter of software — it is a change of borders,
citizenship, currency, armies and international obligations of each of the four.

**The Constitution of the Republic of Poland** permits competences to be transferred to an
international organisation (Art. 90), but by way of a qualified majority or a
referendum — and it does not provide for the abolition of the state. This draft does not change that
and does not try to.

**Four languages are not a community.** A common legal text would require
the alignment of legal systems which — as
[`prawo/COMPARISON.md`](prawo/COMPARISON.md) shows — in three cases out of four
cannot even count their own stock of law.

**The name is incorrect in English.** "Fifth Commonwealth Republic of EU"
is not a correct construction — *commonwealth* and *republic* mean, in this
combination, the same thing, and *of EU* would require an article. The abbreviation `VCWROEU` stays
as the name of the branch, because one does not argue about the name of a branch; if the idea were ever
to go beyond the repository, the name would need rewriting.

---

## Why it is worth publishing nonetheless

Because **a translation has a value independent of the idea that commissioned it**.

The Fifth Republic project is in the first place a diagnosis: 17 countable
pathologies of law-making, with numbers and sources
([`PROBLEM-REGISTER.md`](PROBLEM-REGISTER.md)). Inflation of law, statutes
glued on instead of written, vacatio legis as a fiction, riders, sham
consultation, a tribunal open to capture — **none of these problems is a Polish
speciality**. The Ukrainian, Belarusian and Moldovan reader will recognise most
of them at home, and the solutions from Chapter III of the draft (the legislative footprint,
the balance of regulatory burdens, the obligatory consolidated text) are portable
without any community of states.

On top of that, the mere compilation of the numbers produced a result that was not in the plan:
**three of the four registers cannot answer how much law is in force**,
and two make it difficult to count it from the outside. That is a fact worth publishing
independently of everything else.

---

## Why "Romanian" and not "Moldovan"

Because that is what the law of the Republic of Moldova calls this language today.

- **Hotărârea Curții Constituționale No. 36 of 5.12.2013** (MO No. 304-310
  art. 51 of 27.12.2013) held that the Declaration of Independence of 27 August
  1991 constitutes the original constitutional text and prevails over the text of the
  Constitution in the event of divergence. The Declaration speaks of *limba română*.
- **Legea No. 52 of 16.03.2023** (MO No. 97-99 art. 150 of 24.03.2023) replaced
  throughout the legislation the words *"limba moldovenească"* with the words
  *"limba română"*.
- **Hotărârea Curții Constituționale No. 8 of 11.03.2024** upheld that change.

Art. 13(1) of the Constitution of the Republic of Moldova now reads:
*"Limba de stat a Republicii Moldova este limba română, funcționând pe baza
grafiei latine."*

Calling the directory "Moldovan" would be read in Moldova as taking a side
in a political dispute. The directory is therefore called `ro-MD`.

---

## Contents of the branch

```
pl/      — polski:      CONSTITUTION, RATIONALE, PROBLEM-REGISTER, COMPARISON,
           README, GOVERNANCE, CONTRIBUTING, VCWROEU, templates/ (5 files)
uk/      — українська:  as above.
be/      — беларуская:  as above.
ro-MD/   — română (Republica Moldova): as above.

prawo/COMPARISON.md      — the stock of law of the four states in numbers
prawo/statystyki-ua.json — raw data, Ukraine
prawo/statystyki-by.json — raw data, Belarus
prawo/statystyki-md.json — raw data, Moldova
```

The file names in the language directories are **the same in every language** — so that the
versions can be set side by side line by line and so that the links between documents work
within each language.

**Two things in this section have changed since the branch was written.** The Polish files
were at the root of the repository and are now in `pl/`, because English became the binding
text. And the file names were the Polish ones; they are now the English ones, for the same
reason.

## What is not in this branch

- **Translations of Polish law.** `prawo/MAPA-PRAWA.md` and `prawo/dziedziny/*`
  remain in Polish — it is a list of 20,446 Polish acts, useless outside the
  Polish context and impossible to translate reliably without equivalents
  in those systems.
- **A common constitutional text of the four states.** It did not exist when this branch
  was written, and this branch did not create it. It exists now: the `fifth-commonwealth`
  branch holds [`commonwealth/CONSTITUTION.md`](commonwealth/CONSTITUTION.md), draft 0.2,
  240 articles in 14 Titles, with its own rationale, its own register of open defects and
  translations into the four languages. This sentence is left standing, corrected rather
  than deleted, because a document that quietly edits out its own denials is worth less
  than one that shows where it was overtaken.
- **Verification of the translations by native speakers.** Needed. Submissions:
  <https://github.com/EXAEE/VRP/issues>

---

---

## What happened to this branch afterwards

`VCWROEU` was the translation branch. The work it carried was taken further in
**`fifth-commonwealth`**, which is now the default branch of the repository and contains:

- everything described above,
- `commonwealth/` — the merged constitution of the four states, draft 0.2, in English with
  four translations and a register of its open defects,
- English as the binding text of the whole repository, with Polish moved to `pl/`.

The branch name `VCWROEU` is kept because one does not argue about the name of a branch. The
English name it stands for is still wrong, for the reason given above.

*Branch `VCWROEU`, as at 17 September 2026; this file updated on the
`fifth-commonwealth` branch. A civic project, without institutional affiliation.*
