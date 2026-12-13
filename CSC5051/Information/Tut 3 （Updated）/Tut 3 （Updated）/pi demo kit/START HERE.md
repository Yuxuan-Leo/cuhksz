# Tutorial 3 student demo kit

Start with the part you saw in class. Run commands in a terminal on macOS or Linux, or inside WSL on Windows. Open the terminal in the extracted **pi demo kit** folder. Every command block below starts there. Internet access is needed to install dependencies. Sections 1–3 then run locally without model or GitHub credentials.

| If you are following the slides | Open this part of the kit |
|---|---|
| Slides 4–13 · SMS spam classifier | Section 3 · reproduce the eight measurements or start your own Pi run |
| Slides 18–19 · model-callable tool | Section 2 · call `greet` and inspect the result |
| Slides 30–39 · Superagent behavior | Section 2 · seven repository tests and their source files |
| Slide 41 and the GitHub demo · review the revenue fix | Section 1 · compare the three pull requests and run the independent review tests |
| After class · generate your own Tickets and PRs | Section 4 · live GitHub lab |

## 1. Reproduce the GitHub revenue example

Use Python 3.12 or 3.13. Create a virtual environment and install the two pinned Python packages.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r 03-revenue/starter/requirements.txt
(cd 03-revenue/starter && python -m pytest -q)
```

Two failed tests and one pass are the expected starting result. Open `data/events.csv` in the starter folder. Find the two notifications with event ID `evt_1009`. Both contain 5,000 cents. Counting both produces the incorrect daily total of 20,100 cents.

| Classroom version | What to inspect | Run from the kit folder with the environment active | Expected |
|---|---|---|---|
| PR #2, repair for Issue #1 | `revenue/pipeline.py` and the final review test in `tests/test_revenue.py` | `(cd 03-revenue/pr-2 && python -m pytest -q)` | 5 pass |
| PR #5, replay count for Issue #4 | `count_replays(["A","B","A","A"])` | `(cd 03-revenue/pr-5 && python -m pytest -q tests/test_replays.py)` | 5 pass |
| PR #6, display helper for Issue #3 | `format_cents(5)` | `(cd 03-revenue/pr-6 && python -m pytest -q tests/test_display.py)` | 7 pass |

Try the two functions yourself.

```sh
(cd 03-revenue/pr-5 && python -c 'from revenue.replays import count_replays; print(count_replays(["A","B","A","A"]))')
(cd 03-revenue/pr-6 && python -c 'from revenue.display import format_cents; print(format_cents(5))')
```

Each PR is a separate snapshot. Run the full suite in `pr-5` or `pr-6` with `python -m pytest -q` inside that folder. Both branches inherited the two failing tests from main. PR #5 reports six passes plus those two failures. PR #6 reports eight passes plus the same two failures. Run `python scripts/check_docs.py` inside each snapshot to reproduce the second CI job. It exits successfully without printing anything.

**Reviewer exercise.** Compare the independent expected totals with the repaired pipeline. Keep the holdout folder outside the worker’s checkout in the live exercise.

```sh
python 03-revenue/holdout/expected_totals.py 03-revenue/holdout/holdout_events.csv
(cd 03-revenue/pr-2 && PYTHONPATH="$PWD" python -m pytest -q ../holdout/test_holdout.py)
```

Expected totals are 9,950 and 1,000 cents for November 1 and 2. All five holdout tests pass on PR #2.

## 2. Run the Harness tool and the seven Superagent scenarios

Use Node 22.19+ in the 22.x line or Node 24, plus pnpm 11.7.0. The kit contains the pinned prototype source, lockfile, original tests and a small classroom tool. In a fresh terminal opened at the kit folder:

```sh
cd 02-harness-and-superagent
npx --yes pnpm@11.7.0 install --frozen-lockfile
node classroom/run-greet.mjs Ada
bash classroom/selected-tests.sh
```

Look for `Hello, Ada!` in the tool result. The runner calls the real Harness tool registry with a supplied name. Try another name, or edit the greeting in `classroom/greet-tool.mjs` and run it again. The tool works without a model. For the web UI exercise, run the following from the prototype folder with its dependencies installed and configure your own model in Harness. The first command writes a local overlay with the absolute plugin path for your computer. Open the URL printed by Harness, start a Session, and ask “Use the greet tool to greet Ada.” Expand the call to inspect its input and result.

```sh
node classroom/web-overlay.mjs
npx --yes --package=@deepseek-ai/dsh@0.2.1-rc.3 dsh web --patch ./classroom/cordis.local.yml
```

The test command selects **7 tests in 4 files**. Other tests are skipped by the name filter. The tests supply messages, reviews and worker reports and simulate external services. Here is where to read each scenario inside `02-harness-and-superagent/tests/`:

| Scenario | File | Search in the file |
|---|---|---|
| Authorized request creates a Ticket | runtime.spec.ts | relays an explicit member mention |
| Observe records a proposal, auto accepts under the rule | runtime.spec.ts | assesses a proactive observation |
| A follow-up stays with one Ticket | followups.spec.ts | keeps a listed member |
| A worker is ready while the linked PR is still open | runtime.spec.ts | records worker reports, binds |
| A retry creates a new Assignment on the same Ticket | core-engine.spec.ts | retries a ticket that reported failed |
| Routine progress, a question and a ready report | runtime-concurrency.spec.ts | keeps its progress internal |
| The worker’s question reaches the correct conversation | runtime.spec.ts | asks a question where |

## 3. Reproduce the Pi SMS experiment

In the kit folder activate the Python environment from section 1. Install the SMS dependencies and replay all eight classroom configurations:

```sh
. .venv/bin/activate
python -m pip install -r 01-pi-sms/requirements.txt
python 01-pi-sms/replay_trials.py
```

The replay trains and scores each candidate on the included 3,095 training messages and 1,032 validation messages. Compare the measured false positives and false negatives with the class column. The baseline produced 2 FP and 43 FN. The retained speed candidate used character features up to length three and produced 0 FP and 13 FN. Timing depends on your machine. Read the recorded decisions in [classroom results](01-pi-sms/classroom-results.txt).

**To let Pi choose its own trials**, follow [the Pi starter guide](01-pi-sms/START_HERE.md). It includes the pinned Pi source archive and build commands, the two course extensions, provider login, the extension check and the prompts for the quality and speed experiments. Supply your own model access. A new run may choose different candidates.

## 4. Let Superagent open PRs in your own repository

Follow [the live GitHub lab](LIVE-GITHUB.md) to create your starter repo, connect your agent identity and issue the three classroom requests. The repo and provider account belong to you. The test exercises above can be completed before you set up a live agent.

## Sources

The Superagent source and tests come from [DeepSeek’s prototype at the classroom revision](https://github.com/deepseek-ai/dsh-superagent-prototype/tree/8c32a9dc5d72c033816c6a8110b37f40cf94fba4). Its MIT license is included. The classroom tool adapts the [Cordis tool tutorial](https://github.com/deepseek-ai/deepseek-harness/blob/39163dd30f703a79079e2d2446545cff3c453738/docs/cordis-tutorial/07-into-the-harness.md) to the locked runtime. The revenue lab and independent holdout originate in [the DataCamp example repository](https://github.com/KhalidAbdelaty/superagent-revenue-lab). The starter, PR #2, PR #5 and PR #6 snapshots are from [the classroom repository](https://github.com/rosierao/superagent-revenue-lab), commits `388a5da`, `e9c8891`, `ed77f03` and `f485a3d` respectively. The Pi starter includes SMS data attribution and extension license notices in [SOURCE_NOTES.txt](01-pi-sms/SOURCE_NOTES.txt).
