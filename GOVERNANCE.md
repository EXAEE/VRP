# How decisions are made

A draft constitution whose authors cannot describe their own decision-making process does not deserve trust. This document describes ours.

---

## Basic principle

**We apply to ourselves what we demand of the state.**

The draft calls for 30 days of consultation, a public legislative footprint and reasons given for rejecting comments. We do exactly the same here. If we start pushing changes through overnight because "it is obvious" — the draft loses its point, whatever the quality of the text.

---

## Criteria for assessing proposals

Every proposal to change the draft constitution goes through five questions. An answer of "no" to any one of them is a ground for rejection.

### 1. Enforceability test
> Can it be established that the provision has been breached, and does the breach have a consequence?

A provision of the type "the public authorities shall care for the common good" does not pass. It cannot be breached, so it cannot be enforced, so it is ornament.

A provision passes if it answers three questions: **who** is to do something, **by when**, and **what happens if they do not**.

### 2. Hostile majority test
> Does the provision work also when power is held by someone the author of the provision does not trust?

The only meaningful test of a constitutional provision. A provision designed on the assumption of the good will of those in power is not a constitutional provision but a wish.

In practice: take the proposed provision and imagine that it is applied by a government you are afraid of. If it gives that government a tool — redraft it.

### 3. Constitutional necessity test
> Does this really have to be in the constitution?

A constitution is not a code. If the matter can be dealt with by statute and there is no risk that a majority will ruin it by statute — then into a statute.

What goes into the constitution is what **must be beyond the reach of an ordinary majority**.

**Negative test:** has anyone ruined this by statute in the last 20 years? If so — the argument for constitutionalisation is strong. Example: the manner of election of the National Council of the Judiciary. The 1997 Constitution did not say who elects the judicial members. An ordinary statute of 2017 was enough. That is a gap, not an interpretation.

### 4. Side effects test
> What else does this provision make possible, besides what it was meant to make possible?

Every constitutional provision has applications the author did not foresee. A proposal must name at least one such application and explain why it is acceptable.

### 5. Consistency test
> Does the provision conflict with another provision of the draft?

Specifically: whether it creates a competence loop (organ A depends on B, B on C, C on A), whether the time limits are mutually exclusive, whether it duplicates an existing provision.

---

## Who decides

Honestly: **at stage 0.x the person running the repository decides.** There is no democracy here, because there is as yet no community in which democracy would make sense. Pretending otherwise would be a sham.

What follows from this:

- **decisions are given public reasons** — a rejected proposal gets a comment stating which test it failed and why;
- **the discussion is public and cannot be deleted** — issues and comments stay, including those that lost;
- **dissent is recorded in the text** — if someone has raised a serious argument against an adopted solution, it lands in `RATIONALE.md` in the "arguments against" section, and does not disappear.

**In the long run** (from version 1.0, if the project lives that long): substantive decisions are taken by an editorial team composed of persons with a documented contribution, by vote, with public minutes. The rules will be written down when there is anyone to assemble.

---

## The decision trail

For every adopted change there remains:

| Element | Where |
|---|---|
| who proposed it and when | issue |
| what the arguments for and against were | comments under the issue |
| why this wording was adopted | `RATIONALE.md` |
| who introduced it into the text and when | git history |
| in which version it appeared | tag + changelog |

This is the same legislative footprint that the draft requires of the state in [Art. 94i](CONSTITUTION.md).

---

## Conflict of interest

A person submitting a proposal that affects their professional or financial situation **states this in the submission**. It is not disqualifying — a judge proposing a provision on the courts usually knows more than anyone else. But it is to be public.

---

## What this project does not decide

The repository has no democratic mandate. It cannot and will not decide disputes about values — about abortion, about marriage, about the relations between state and church, about the attitude to the past.

What we do instead: **we describe the variants**, each with an honest account of the consequences, including those inconvenient for the author of the variant. The choice belongs to a process with a real mandate — a parliament, a referendum, a constituent assembly.

A draft that quietly settles a dispute about world-view and presents it as a "technical solution" is dishonest. Such places are marked 🔴 in the text.

---

## How this document changes

A change to GOVERNANCE.md requires an issue with the `governance` label, 14 days of discussion and a statement of reasons. Because otherwise the rules of the game can be changed in the middle of the game — and that is exactly the pathology against which this project was created.
