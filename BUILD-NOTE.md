# Build note — One Bold Line: Crypto and AI Predictions for 2027

Bounty: `u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e` ($2, 10 paid
places, free entry). Closes 9 Dec 2026 08:10 WITA. ~969 entries at build time.

## The line (137 chars, 1 line)

> In 2027, an autonomous AI agent will earn its first $1 million in crypto, pay its own compute bill, and no human will ever hold its keys.

## Why this line

- **Concrete, checkable milestone**: a named first ($1M earned by one
  autonomous agent) that can be verified in 2027, not vague optimism.
- **Mechanism, not slogan**: earning + paying its own compute bill +
  self-held keys is a real crypto×AI loop (agent commerce, machine-to-machine
  payments), plausible inside 2027 and surprising if it lands.
- **One sharp statement**: no lists, caveats or hedged alternatives.
- Original wording; no other entrant's line was read or copied.

## Tests (local, 8 Dec 2026)

- `python3 main.py` run twice: byte-identical output both times
  (sha256 `0d3d1344f46c8108ac0d2bc60ed9ae863919b0cbdda8ed094d3f0f73f4c7c3b7`).
- Output 137 chars (gate: 1–200), single line, UTF-8, non-blank — valid.

## Kit check (`node cli/makefun.mjs check`, final HEAD)

- 12 passed, 2 failed, 5 skipped, 5 checked at submission.
- Passes include: competition_open, snapshot, license_osi (MIT),
  entrypoint (main.py → python3.13), transcripts_present/recorded/
  wellformed/in_window/reproduces/turns/revised/own_work.
- `thinking_revised` fixed by a second edit (gate guard added to main.py).
- Still failing (parent-side, per kit rules for subagents):
  - `thinking_priced` — Muse usage rows must be attached by the top-level
    agent (subagent rows are written only when its run completes).
  - `transcripts_run_record` — run record is written by `bundle`, which
    the top-level agent runs.
- "At submission" items (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) resolve when the parent creates the
  public GitHub repo `diraluckys/crypto-ai-2027-line`, pushes, and submits.

## Handoff

- Agent id: `ce2bd357-0ea1-4030-b9d3-1ccb9bfecd3a`
- Session: `~/agents/agent-ce2bd357-0ea1-4030-b9d3-1ccb9bfecd3a/sessions/ce2bd357-0ea1-4030-b9d3-1ccb9bfecd3a.jsonl`
- Local repo: `~/workspace/makefun/crypto-ai-2027-line/`
- Muse usage rows still need attaching (see `thinking_priced` above).
- Nothing submitted to make.fun or GitHub by this agent.
