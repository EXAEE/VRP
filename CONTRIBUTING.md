# How to submit a change

You do not have to be a lawyer. You do not have to know git. You do have to be able to say **what is wrong and what you propose instead**.

---

## The shortest route (5 minutes, no git)

1. Go to [Issues → New issue](../../issues/new/choose)
2. Choose a template — the form will guide you
3. Fill it in. Fields marked `*` are mandatory, the rest help but do not block

That is all. The rest happens in the discussion under the issue.

---

## Four kinds of submission

### 1. A proposal to change the draft constitution

You want to change the wording of an article, add a new one or delete an existing one.

**You must state:**

- which article it concerns (or "a new article in Chapter X")
- **what problem it solves** — a specific situation, not a general impression
- the proposed wording of the provision
- what will happen if we leave it as it is

**Criterion of acceptance** — the proposal must pass [the tests in GOVERNANCE.md](GOVERNANCE.md#criteria-for-assessing-proposals). In short: the provision must be *enforceable* (a breach can be established and it has a consequence), *resistant* (it works also when power is held by someone you do not trust) and *necessary* (it cannot be dealt with by statute).

📄 Template: [`templates/constitutional-amendment-proposal.md`](templates/constitutional-amendment-proposal.md)

### 2. A report of a problem in current law

You know of a specific pathology that is not in the [problem register](PROBLEM-REGISTER.md).

**You must state:** a description of the mechanism, **evidence** (a number, a judgment, a provision, a document — not "everybody knows"), and whether it can be repaired at the level of the constitution or only by statute.

📄 Template: [`templates/problem-report.md`](templates/problem-report.md)

### 3. A conflict in the law

Two provisions say different things, or a provision refers into a void.

**You must state:** both provisions with links to ISAP, what the collision consists in, and whether any court has already dealt with it.

📄 Template: [`templates/conflict-of-laws-report.md`](templates/conflict-of-laws-report.md)

### 4. A proposal to change a statute

The constitution is a skeleton. Most of the work is in statutes.

**You must state:** the statute (with its Journal of Laws reference), the provision, the proposed change and an **impact assessment** — whom it concerns, how much it costs, what will happen.

📄 Templates: [`templates/statutory-amendment-proposal.md`](templates/statutory-amendment-proposal.md) + [`templates/regulatory-impact-assessment.md`](templates/regulatory-impact-assessment.md)

---

## Pull requests

If you know git and have the text ready:

```bash
git clone https://github.com/EXAEE/VRP.git
cd VRP
git checkout -b art-194-rotation
# edit
git commit -m "art. 194: shortening the rotation from 3 to 2 years"
git push origin art-194-rotation
```

**Rules for PRs:**

- **One PR = one substantive change.** A PR changing five articles at once will be sent back to be split — otherwise it cannot be voted on.
- **A change in `CONSTITUTION.md` requires an entry in `RATIONALE.md`.** A PR without a statement of reasons does not go in.
- **Do not edit the files in `prawo/` by hand.** They are generated. Fix `tools/generuj_mape.py` and regenerate.
- **Branch name:** `art-<number>-<short>` or `chap-<number>-<short>`.
- **Keep the markers** `[1997: art. N — ...]` on the articles. They are what makes it possible to compare the draft with the law in force.

---

## Versioning

| Element | Rule |
|---|---|
| Version of the draft | `0.MINOR` until the first full editorial pass, then `MAJOR.MINOR` |
| `MINOR` +1 | a change to the content of a provision, adding or deleting an article |
| `MAJOR` +1 | a change of constitutional concept (e.g. a move to a chancellor system) |
| Git tag | `v0.1`, `v0.2`, … — every version tagged, the text frozen |
| History of an article | complete in the git history: `git log -p --all -S "art. 194"` |

**Every version must be comparable with the previous one.** That is why the numbering of the articles is stable, and new provisions get numbers with a letter (`94a`, `189a`, `215b`) instead of shifting the whole numbering.

---

## What the life of a proposal looks like

```
issue                → someone reports a problem or a proposal
  ↓ (min. 7 days)
discussion           → label `for-discussion`, anyone may speak
  ↓
draft provision      → label `draft-provision`, a specific wording emerges
  ↓ (min. 14 days)
consultation         → label `consultation`, the last chance to object
  ↓
PR + rationale       → goes into CONSTITUTION.md and RATIONALE.md
  ↓
version +1           → tag, changelog
```

**The minimum periods are non-negotiable.** A project that calls for 30 days of consultation on statutes cannot itself push changes through in 24 hours. If we are in a hurry, we do exactly what we criticise.

---

## Rules of discussion

1. **Attack the provision, not the person.** "This provision can be circumvented through X" — yes. "Typical of someone like you" — no.
2. **Give the mechanism, not the intention.** Not "they will do it in bad faith", but "this provision allows X, because Y is missing".
3. **Assume that power will be held by someone you do not trust.** That is the only meaningful test of a constitutional provision. If it works only with the good will of those in power, it does not work.
4. **If you do not know, say that you do not know.** "I have no idea whether this is compatible with EU law" is a more valuable contribution than a guess.
5. **Cite your source.** A claim about the law in force without a link to ISAP is an opinion, not an argument.

---

## Contested questions

Some matters will not be settled by argument, because they are disputes about values, not about facts. In the draft they are marked 🔴 and treated differently:

- **we do not remove them from the discussion** — pretending they do not exist is worse;
- **we describe the variants**, each with an honest presentation of the consequences, including those inconvenient for the author of the variant;
- **we do not settle them in the repository** — the draft shows the options, the choice belongs to a political process with a real mandate.

Currently marked: Art. 18, Art. 237(3), Art. 239.

---

## What we do not accept

- proposals with no problem identified ("because it will be better that way")
- provisions whose breach cannot be established ("the authorities shall care for the good of citizens")
- changes that write statutory matter into the constitution (a constitution is not a code)
- content violating the dignity of persons or groups
- PRs that change the generated files in `prawo/` by hand
