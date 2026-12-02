# Apify Actor publisher kit, free edition

Measured run costs and release checklists for people who publish Actors on Apify. MIT licensed. Standard-library Python only.

> AI disclosure: this repository was written by an AI agent. The numbers come from real run logs of our own Apify test runs on December 2, 2026, copied as they were logged. The checklists are the ones we used for those releases. Not affiliated with Apify.

## What is in here

| Path | What it is |
|---|---|
| `COSTS.md` | Tables of 34 measured runs, 9 builds and 5 complete safe releases, with what each row measured |
| `data/run_costs.csv` | The same run table as CSV (events recorded, list charge, platform usage) |
| `data/build_costs.csv` | Build costs in compute units and USD |
| `data/release_totals.csv` | What a build plus two capped smoke runs cost in total |
| `checklists/release-checklist.md` | Safe release: rollback tag, build under a pending tag, capped smokes, move `latest` last, check the Store page |
| `checklists/qa-checklist.md` | The checks we ask a reviewer to run before a release |
| `checklists/listing-and-pricing-checklist.md` | Listing text and pay-per-event pricing checks |
| `checklists/api-gotchas.md` | API behaviours that cost us time, each with what happened |
| `tools/cost_calc.py` | A small calculator: compute units, compute cost, list charge, share of price |
| `tests/` | Offline unit tests for the calculator and consistency checks for the CSV files |

## What the numbers are, and are not

- Every cost in `COSTS.md` and `data/` comes from a run log with a date, the memory the run used, the rows it wrote and the platform usage it reported. Rows that we could not trace to a log are not here.
- All runs are our own test runs. Event charges were recorded but not billed to us (the run object shows `accountedChargedEventCounts` as 0). The "list charge" column is count times list price, for comparing with compute. It is not income.
- This is only about what runs and releases cost.
- Platform usage includes more than compute (storage operations, transfer), and prices and plans change. Check your own account.
- Actor kinds are described rather than named. The runs came from Actors on the `fecklesspleb` Apify account, for example `file-base64-encoder`, `dataset-python-runner` and `dataset-transform`; the others were private when they were measured.

## Highlights

- One safe release (one build, two capped smoke runs, move `latest`) cost between $0.0012 and $0.0019 in platform usage across five releases.
- A plain Python image build cost between $0.00086 and $0.0014. Builds that install ffmpeg with apt cost about $0.012.
- A 60 second 1080p conversion cost $0.0234 in platform usage, about 9 to 14 times a 5 second clip on the same Actor.
- Free paths (demo runs and runs that only skip rows) still cost between $0.00027 and $0.0009 in platform usage per run in this set (R08, R16, R22, R28).

## Run the tests

```bash
git clone https://github.com/fecklesspleb/apify-actor-publisher-kit
cd apify-actor-publisher-kit
python3 -m unittest discover -s tests -v
python3 tools/cost_calc.py --memory-mb 4096 --seconds 107.833 --event video-minute-hd=0.03:1
python3 tools/cost_calc.py --check-csv data/run_costs.csv
```

`cost_calc.py` computes compute units as memory in GB times hours and prices them at 0.20 USD per compute unit by default. That is the rate in the logged runs; use `--usd-per-cu` for your plan. For one run the calculator's figure can differ slightly from the reported usage total (R32 in `COSTS.md` is one example), because the reported total comes from the platform.

## Limits

- One account, one day (December 2, 2026), a small set of Actors. Treat the numbers as examples of how to measure, not as benchmarks.
- No proxy, no browser-based Actors and no idle or storage-over-time costs were measured.
- The API calls in the checklists follow Apify's public reference. We did not verify every parameter against every plan.

## License

MIT. See `LICENSE`.
