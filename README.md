# Council of Sumer

Five AI advisors with clashing goals run an ancient city together, and there is no king to break ties.

We took *Hamurabi* (1968), the original city-management game, and replaced the ruler with a council. Each year the city decides how much land to trade, how much grain to feed its people, and how much to plant. Five agents, each its own process, argue one at a time over AGNTCY SLIM, a messaging layer for agents, and then vote. If they deadlock, you decide.

![Five advisors around the city square](docs/devpost-thumbnail.png)

With the same model and the same 16 cities, the council kept its city in 73% of reigns, against 56% for one LLM alone, and starved 27% fewer people.

We built it at the UCSC AI Hackathon @ SF Tech Week (October 10-11, 2026) for the Cisco Outshift track "When AI Agents Disagree", Level 3: Build a collective intelligence.

## Results

Each decider played 16 seeded five-year reigns, run live with `deepseek-v4.1-flash`. The full table is in [results/bench.md](results/bench.md).

| Decider | Reigns survived | Starved per reign | Least-satisfied advisor | Mean score |
|---|---|---|---|---|
| Council of five LLM advisors | 73% (11 of 15) | 29.3 | 0.92 | -75 |
| One LLM, every goal in one prompt | 56% (9 of 16) | 40.4 | 0.86 | -722 |
| Rule-based rulers (no LLM, exact rules, searches every plan) | 100% | 0 | 0.99 | 1,190 to 1,221 |

Rule-based rulers search every legal plan with the exact game rules, so they mark a ceiling. Neither LLM decider reaches it. One council reign deadlocked and is excluded.

## How it works

The Provider wants everyone fed, the Farmer wants to plant, the Merchant wants land, the Priest wants grain in reserve, and the Villager plays for the score alone. Advisors take turns proposing a plan or backing one. After each round you can send an event such as a plague or a good harvest, which changes the game and makes everyone vote again.

A plan passes by consensus or by majority, with the dissent on record. A close split goes to a runoff between two plans, and a deadlock comes to you.

![The council debating, with the transcript on the right](docs/chamber-debate.jpg)

- [How the council works](docs/how-it-works.md): voting rules, architecture, custom councils, private rulebooks, voices and game rules
- [Running and developing](docs/development.md): commands, cost, replay and project layout
- [Live demo script](DEMO.md)

## Quick start

You need [uv](https://docs.astral.sh/uv/). You do not need Docker.

```bash
cp .env.example .env      # set BAYLEAF_API_KEY and SLIM_SHARED_SECRET
uv sync
uv run sumer up           # then open http://localhost:8000
```

`SLIM_SHARED_SECRET` must be at least 32 characters. Generate one with `python3 -c "import secrets; print(secrets.token_hex(32))"`. Set `ELEVENLABS_API_KEY` too if you want voices.

To see the interface without an API key, run `uv run python scripts/fake_chamber.py` and open http://localhost:8010. To run the tests, use `uv run pytest`.

## Team

Built by [Eric Xu](https://github.com/ericxu1070), [tsatoper](https://github.com/tsatoper) and [Annie Saban](https://github.com/anniesaban).
