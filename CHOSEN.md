# CHOSEN — the winning line

**Winner (47 chars, 47 bytes):**

```text
fix: checkout charged twice; patched 5pm Friday
```

## Candidates (all written for this entry, no ticket numbers, no exclamation)

| # | Line | Bytes |
|---|------|------:|
| A | `fix: checkout charged twice; patched 5pm Friday` | 47 |
| B | `fix: checkout charged twice; patched before the weekend` | 55 |
| C | `fix: stop checkout charging customers twice` | 44 |
| D | `fix: payments charged twice; fixed before Friday close` | 54 |
| E | `fix: checkout double-charge; stopped for the weekend` | 52 |

## Round-robin (pairwise, both orders, judged on the brief's criteria in order)

The brief is lexicographic: the first criterion where two lines differ decides.

- **A vs B** — Criterion 1: A names "5pm Friday" outright, so it reads most
  clearly as a genuine Friday 5 PM hotfix line; B only implies Friday via
  "the weekend". A also wins criterion 2 (47 vs 55 bytes) and criterion 4
  (the exact hour is the situation, not a decoration). **A wins.**
- **A vs C** — Criterion 1: C carries no Friday marker at all and could be
  any day's fix; A is unmistakably the Friday 5 PM line. **A wins.**
- **A vs D** — Criterion 1: both are Friday lines, but A names the exact
  hour; criterion 2: A is shorter (47 vs 54). **A wins.**
- **A vs E** — Criterion 1: A states the hour; E only implies Friday via
  "the weekend". **A wins.**
- **B vs C** — Criterion 1: B signals Friday, C does not. **B wins.**
- **B vs D** — Near-tie; B wins by a hair on criterion 4 ("the weekend" is
  the Friday feeling itself, "Friday close" is just a clock reading).
- **B vs E** — Criterion 2: E is shorter (52 vs 55). **E wins.**
- **C vs D** — Criterion 1: D is a Friday line, C is not. **D wins.**
- **C vs E** — Criterion 1: E signals Friday, C does not. **E wins.**
- **D vs E** — Criterion 1: D names Friday explicitly, E only implies it.
  **D wins by a hair.**

## Verdict

A wins all four of its pairings. It is the only candidate that (1) is
unmistakably a Friday 5 PM hotfix line, (2) names the break and the fix in
the fewest hard words, (3) reads like a real `fix:` subject in a shared
history, (4) draws its wit from the hour itself rather than a pun, and
(5) shows restraint — no filler, no ticket noise, no exclamation. Its 47
bytes also keep it ahead of B, D and E on the byte tie-break; only C is
shorter, and C loses on criterion 1, which outranks the tie-break.

No free model key was available in this session (no OPENROUTER_API_KEY or
GROQ_API_KEY in the environment), so the round-robin above is a structured
self-judgement against the published brief, not a model blind test. The
self-judgement was done pairwise in both orders, as the judge itself runs
each game twice, once per label order.
