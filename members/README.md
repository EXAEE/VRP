# Constitutions of the member states — reference copies

The Constitution of the Fifth Commonwealth cites its sources article by article:
`[UA: art. 17(7)]`, `[MD: art. 11(2)]`, `[BY: art. 89¹]`, `[PL: art. 90]`. A marker is only
worth anything if the reader can follow it. This directory is where it leads.

Each of the four constitutions **in force** is here in its **authentic language**, fetched from
the state's own portal and checked article by article, and beside it in the **other three
languages and English** — so that a reader in any of the four countries can read all four.

> **These are laws, not drafts.** Nothing here is proposed, amended or commented on. The
> authentic text of each constitution is the one published by its state; every copy here says
> so in its header and links it. Where a copy and the state's text diverge, the state's text
> governs, and the divergence is a bug to report.

## The matrix

| Constitution | Authentic text | English | Polski | Українська | Беларуская | Română |
|---|---|---|---|---|---|---|
| 🇵🇱 Republic of Poland, 1997 (as amended 2006, 2009) | [**pl**](pl/CONSTITUTION.pl.md) | [en](pl/CONSTITUTION.en.md) ¹ | — | [uk](pl/CONSTITUTION.uk.md) | [be](pl/CONSTITUTION.be.md) | [ro](pl/CONSTITUTION.ro.md) |
| 🇺🇦 Ukraine, 1996 (rev. 01.01.2020) | [**uk**](uk/CONSTITUTION.uk.md) | [en](uk/CONSTITUTION.en.md) ¹ | [pl](uk/CONSTITUTION.pl.md) | — | [be](uk/CONSTITUTION.be.md) | [ro](uk/CONSTITUTION.ro.md) |
| 🇧🇾 Republic of Belarus, 1994 (ed. 2022) | [**be**](be/CONSTITUTION.be.md) | [en](be/CONSTITUTION.en.md) ¹ | [pl](be/CONSTITUTION.pl.md) | [uk](be/CONSTITUTION.uk.md) | — | [ro](be/CONSTITUTION.ro.md) |
| 🇲🇩 Republic of Moldova, 1994 (republished 2024) | [**ro**](ro-MD/CONSTITUTION.ro.md) | [en](ro-MD/CONSTITUTION.en.md) ¹ | [pl](ro-MD/CONSTITUTION.pl.md) | [uk](ro-MD/CONSTITUTION.uk.md) | [be](ro-MD/CONSTITUTION.be.md) | — |

¹ **The English copies are the states' own translations**, not ours: the Sejm Chancellery's
(Poland), the Verkhovna Rada's official translation (Ukraine), the National Centre of Legal
Information's (Belarus), and the Constitutional Court's 2025 edition (Moldova). They are
reproduced as published, with every editorial touch listed in the file's header. Where a
state's translation writes a figure differently from its own authentic text (the Sejm writes
«2/3» where the Polish says «dwie trzecie»), the header says so; nothing was "corrected" to
make a check pass.

**Every other cell was translated for this repository, from the authentic text, with a language
model, and has not been checked by a sworn translator.** Each such file opens with a notice
saying exactly that. The authentic text of the other three constitutions was used as the
register reference for each target language, so a Ukrainian reader of the Polish constitution
meets the vocabulary of their own.

## Where the copies come from

| | Source used | Consolidation |
|---|---|---|
| 🇵🇱 | ISAP (Sejm) — consolidated PDF `D19970483Lj.pdf`; cross-checked against the Sejm's HTML | Dz.U. 1997 nr 78 poz. 483, as amended Dz.U. 2006 nr 200 poz. 1471 and 2009 nr 114 poz. 946 |
| 🇺🇦 | zakon.rada.gov.ua `254к/96-вр` (print view) | revision of 01.01.2020 (Law № 27-IX); official interpretive annotations stripped, the six «excluded» markers kept |
| 🇧🇾 | president.gov.by, Belarusian version | edition in force since 15 March 2022; superscripted articles written `89-1` |
| 🇲🇩 | legis.md doc 145723, republished text | Monitorul Oficial nr. 466 of 13.11.2024, art. 635 — includes Law 52/2023 («limba română») and Law 244/2024 (EU integration, Title V¹) |

## What was found while copying — and not silently fixed

- **Belarus, art. 15.** The Belarusian-language page of the President's portal omits the
  second part of art. 15 added in 2022 («the State ensures the preservation of historical
  truth and of the memory of the heroic feat of the Belarusian people…»). The Russian page of
  the same portal has it, and so does the NCLI English translation. The copy here includes it
  and says in its header where it came from. A reference copy that reproduced the page rather
  than the law would be a copy of a bug.
- **Moldova, final art. IV.** The legis.md text lost a superscript: «articolul 71 din Codul
  penal» is art. 7¹ of the 1961 Criminal Code. Restored; noted in the header.
- **Ukraine, arts. 121–123** do not exist: Chapter VII (Prosecution) was excluded in 2016 and
  its subject moved to art. 131-1. The copy keeps the chapter heading with the source's own
  exclusion marker, so a citation to art. 122 lands on an explanation rather than on nothing.
- **Poland, Sejm's English page** prints two paragraphs of art. 131 and two of art. 162 as
  sub-items because of a stray `</OL>`; corrected to paragraphs, as the Polish text has them.

## How to check a copy

```python
import re
def digits(p):
    t = open(p, encoding='utf-8').read()
    return re.findall(r'\d+', t[t.index('\n## '):])
a = digits('members/uk/CONSTITUTION.uk.md'); b = digits('members/uk/CONSTITUTION.pl.md')
print(len(a), len(b), a == b)
```

For the twelve translations made here the digit sequence is **identical** to the authentic
text — every article number, paragraph number, date and threshold in the same order. That
catches a dropped article, a renumbered cross-reference and a threshold written out in words
where the law writes a figure (it caught one: «1/5 of the statutory number of Deputies»
rendered in words in one draft). It cannot catch a wrong word. That is what the
[translation-error form](../../../issues/new?template=translation-error.yml) is for.

## What this directory is not

- Not a proposal for any of the four states. No article here is marked, amended or argued
  with; the drafts live in [`../commonwealth/`](../commonwealth/) and [`../CONSTITUTION.md`](../CONSTITUTION.md).
- Not a substitute for the state's own publication. Cite the state; use these to read.
- Not kept current automatically. Each header gives the consolidation date. If a state amends
  its constitution, the copy is stale until someone refetches it — and says so.
