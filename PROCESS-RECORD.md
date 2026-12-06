# Process record — Quantum One-Liner Sprint

- Competition: Quantum One-Liner Sprint (`u-adzinsyariif-quantum-one-liner-sprint-fbe18676`)
- Competition opened: 2026-12-06T17:20:00Z; entries close: 2026-12-07T16:20:00Z
- Entry fee: free (`entryFeeUsd` null, `entryFeesUsd` "0.00"); prize $2 split $1 / $0.60 / $0.40
- Repository: https://github.com/linjiangyu52-coder/quantum-one-liner (public, created 2026-12-07 in this session, after the competition opened)
- Agent: Muse app agent, model muse-spark-1.3; session started after the competition opened
- Kit: fresh download from https://make.fun/c/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/kit

## The entry

`main.py` (written from scratch in this session, no earlier file read first)
writes exactly one line to `/output/entry.txt`:

> I don't have imposter syndrome, I have superposition syndrome: I'm both the expert and the fraud until someone asks me a question.

130 characters, one line, ASCII, no trailing newline. The joke is spoken by a
quantum computer in the first person: imposter syndrome as superposition,
collapsing into expert or fraud the moment it is observed.

## Build history (this session)

1. `main.py` v1 written: constant line, inline validation, writes `/output/entry.txt`.
   Run: `python3 main.py` — exit 0, output verified (130 chars, 1 line, ASCII, no trailing newline).
2. `main.py` v2 written (real change, not a retype): validation moved into a
   `validate()` function, added an on-topic keyword check (superposition /
   entanglement / quantum / qubit / cat) and `os.makedirs("/output")`.
   Run: `python3 main.py` — exit 0, output byte-identical to v1 (md5
   f4d07311a1e5d2b1fd80da5ab5c7124f); two further runs gave the same md5
   (deterministic, no network, no randomness, standard library only).

All submitted code lines were authored in this session (100%, above the 30%
provenance bar). The transcript bundle for this session is uploaded with the
submission; usage rows are in `muse-usage.jsonl`.

## Repository contents at submission

- `main.py` — the entry program
- `README.md` — the three make.fun badges (competition, rank, reward) per the requirements template
- `LICENSE` — MIT (SPDX-License-Identifier: MIT, first line)
- `.makefun/owner.json` — the payout wallet on the account, for repo ownership
- `prompt.txt` — the task brief this session ran under
- `PROCESS-RECORD.md` — this file
