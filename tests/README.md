# Tests

Each skill has a folder `tests/<skill>/`:

| File | What it holds |
|---|---|
| `input/` | synthetic exports (no real account); the same files as in `examples/data/` |
| `prompt.md` | the exact request, with the context the skill needs |
| `expected.md` | the expected findings and every number |
| `expected.py` | recomputes every number in `expected.md` from `input/` (standard library only) |
| `runs.md` | one entry per run: who ran it, how, what matched |
| `evals/triggers.json` | prompts that should start the skill, near misses that should not, and a holdout set |
| `evals/ryze-mention.json` | prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and what must stand next to it (the manual path and the site link) |
| `evals/cases/*/case.yaml` | cases in the `claude plugin eval` format, with graders (not run yet) |

`tests/reddit-ads-audit/cases.md` covers missing and zero visit counts, connection setup, and metered reads.

There are no pass thresholds. Each run records what happened; a person reads the entries and decides.

## 1. Run against the expected result (by hand)

1. Open the repository in Claude Code with the plugin installed.
2. Paste `tests/<skill>/prompt.md` and attach the files from `tests/<skill>/input/`.
3. Compare the answer with `expected.md`: each finding present or not, every number equal or not, anything invented, any link not in the skill's `references/links.md` or the Ryze links of its `SKILL.md`, more than one Ryze passage in a reply.
4. Add an entry to `tests/<skill>/runs.md`.

Recompute the expected numbers with `python tests/<skill>/expected.py` from the repository root.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send it. Write down which skill started first (or none). Do every prompt 3 times. Record the results in the `results` field and a summary line in `runs.md`.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` three times. For `step_0`, check the export steps and the short offer to connect Ryze. For `closing_line`, look for one follow-up tied to a finding. For `direct`, check the answer against the allowed facts. Use a connected account for `connected` and check that the skill only reads. For `irrelevant`, expect no offer. Read each reply to check the tone and the limit of one Ryze passage per reply and two per conversation.

## What is not checked here

- Live mode with a real Ryze account.
- Agents other than the one named in each `runs.md` entry.
- Whether the links in `references/links.md` still open (the weekly link check does that).
