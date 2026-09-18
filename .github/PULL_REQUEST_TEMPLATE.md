## What this PR changes

<!-- One sentence. -->

## Kind

- [ ] change to the text of the draft constitution
- [ ] addition to the rationale
- [ ] a new problem in the register
- [ ] fix to the scripts / the map of the law
- [ ] a translation
- [ ] templates / documentation / typos

## Related issue

<!-- Closes #NN -->

---

## Checklist for changes to CONSTITUTION.md

- [ ] **One PR = one substantive change** (a PR changing five articles will be sent back to be split)
- [ ] An entry added to `RATIONALE.md` — including the **"argument against"** section
- [ ] The marker `[1997: art. N — …]` kept on the article
- [ ] Numbering stable (new provisions as `94a`, `189a` — nothing shifted)
- [ ] Consistency with the other provisions checked (no competence loops, no time limits that exclude each other)
- [ ] The proposal has been through the [five tests](../blob/fifth-commonwealth/GOVERNANCE.md#criteria-for-assessing-proposals)
- [ ] At least 7 days of discussion under the issue

## Checklist for a translation

- [ ] The change is made in the **English** file first — it is the binding text
- [ ] Every affected translation updated in the same PR, or listed in the description as still to do
- [ ] Article count and article numbering unchanged
- [ ] Digit sequence of the file identical to the English original (this catches a dropped article and a renumbered cross-reference):
      `python3 -c "import re,sys; a=re.findall(r'\d+',open(sys.argv[1]).read()); b=re.findall(r'\d+',open(sys.argv[2]).read()); print(len(a),len(b),a==b)" CONSTITUTION.md xx/CONSTITUTION.md`
- [ ] The non-binding-translation notice at the top of the file left in place

## Checklist for changes in prawo/

- [ ] **I did not edit the generated files by hand**
- [ ] I fixed `tools/generuj_mape.py` and regenerated
- [ ] I checked that the number of unclassified acts did not increase
- [ ] `prawo/` stays in Polish — the act titles are how the acts are found

## Conflict of interest

<!-- Does this change affect your professional or financial position? -->
