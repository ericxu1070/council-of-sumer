# Running and developing

Setup is in the [README](../README.md#quick-start). The live demo script is in [DEMO.md](../DEMO.md).

## Commands

```bash
uv run pytest                                      # unit tests
uv run python scripts/fake_chamber.py              # scripted UI preview, no LLM (:8010)
uv run python scripts/rehearse.py 3 11 --batch 3   # rehearse candidate demo seeds
uv run sumer bench --seeds 16                      # council vs baselines
```

## Cost and replay

- Every LLM reply is cached in `.cache/llm/` by prompt hash, so a rehearsed seed replays offline.
  A different scout event changes the prompt and adds calls.
- `LLM_BUDGET_USD` (default $3.00) is a hard cap. Past it, advisors skip their turns; there is
  no fallback vote. `scripts/rehearse.py` marks a seed UNUSABLE if any turn was skipped.
- The default council uses up to 30 LLM calls per year before retries.
- `.env.example` lists every setting: `REIGN_YEARS`, `MAX_ROUNDS`, `PACE_S`, voices.

Checked-in `results/bench.*` come from a live 16-seed run under the current rules
(`uv run sumer bench --seeds 16`, about 12 minutes and under $1 of LLM calls with `BENCH_CONCURRENCY=8`). Regenerate the
Devpost image from them with `uv run python scripts/devpost_stats.py` (writes `docs/devpost-stats*.png`).
The 3:2 gallery thumbnail `docs/devpost-thumbnail.png` comes from `scripts/devpost_thumbnail.cjs`
(Playwright on `NODE_PATH`); its survival figures are written in the script.

## Project layout

```
src/sumer/
  game.py          Hamurabi rules, seeded dice, ratings
  advisors.py      mandates and plain-English plans
  agent.py         one advisor's LLM choices and trace
  deliberation.py  the council protocol: turns, stop rules, runoff, escalation
  scouts.py        user-chosen scout events
  narrator.py      the winner's year-end speech and the headline number
  voice.py         ElevenLabs voices: seats, narrator, herald; disk cache
  clamor.py        fixed shout phrases for the Clamoring toggle
  protocol.py      Brief / Ballot wire format and request binding
  transport/       slim.py (AGNTCY) and inproc.py (tests)
  web.py           FastAPI + SSE chamber
web/               the chamber UI
scripts/           fake_chamber.py (UI preview), rehearse.py (live rehearsal),
                   devpost_stats.py and devpost_thumbnail.cjs (Devpost images),
                   check_city_ui.cjs (browser smoke check)
tests/             unit tests
oasf/              OASF agent records (JSON) for the five default advisors, for AGNTCY directory tooling
devpost-shots/     Devpost submission screenshots (docs/ holds the README and Devpost images)
```
