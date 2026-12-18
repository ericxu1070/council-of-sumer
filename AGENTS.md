# Council of Sumer

Python 3.13 multi-agent city game: five LLM advisors with competing goals govern ancient Sumer
(Hamurabi, 1968) by debating over AGNTCY SLIM, shown in a browser chamber. See README.md.

## Layout

- `src/sumer/`: package (`config.py` settings, `game.py` rules, `advisors.py`, `agent.py`,
  `deliberation.py`, `transport/` (`slim.py`, `inproc.py`), `web.py` FastAPI + SSE, `cli.py`)
- `web/`: chamber UI
- `scripts/`: `fake_chamber.py`, `rehearse.py`, `devpost_stats.py`, `check_city_ui.cjs`
- `tests/`: pytest suite
- `oasf/`: OASF agent records; `devpost-shots/`, `docs/`: submission and README images
- `results/`: saved bench results

## Commands

```bash
uv sync
cp .env.example .env                # then fill it in
uv run sumer up                     # SLIM node + 5 advisors + web chamber on :8000
uv run pytest                       # tests, no network or API keys needed
uv run python scripts/fake_chamber.py   # scripted UI preview, no LLM (:8010)
uv run sumer bench --seeds 16       # council vs baselines (spends LLM budget)
```

## Environment

Read once in `src/sumer/config.py`; `.env.example` lists every variable.

- `BAYLEAF_API_KEY`, `BAYLEAF_BASE_URL`, `BAYLEAF_MODEL`: live LLM (required for real runs)
- `SLIM_SHARED_SECRET`: required for `TRANSPORT=slim`, at least 32 chars, no default
  (generate: `python3 -c "import secrets; print(secrets.token_hex(32))"`)
- `LLM_BUDGET_USD`: hard cap on LLM spend; `ELEVENLABS_API_KEY`: optional voices

## Do not

- Commit `.env` or any secret value; never reintroduce a default for `SLIM_SHARED_SECRET`.
- Run `sumer bench` or live games without being asked: they spend real money.
- Hand-edit `uv.lock`.
