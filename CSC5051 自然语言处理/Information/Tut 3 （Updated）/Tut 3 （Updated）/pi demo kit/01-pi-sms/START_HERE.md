# Pi + SMS: student starter

This folder is the starting point for a new AI-assisted experiment. It contains no completed experiments or teacher API credentials. Pi itself is the harness. You do **not** need to clone autoresearch separately: the course version and the bounded error-analyst extension are included.

## What you need

- Git, Node.js **22.19+**, Python **3.12+** (the classroom evaluator was run with Python 3.13).
- Your own supported model/provider access. Pi is not the model and does not include free model inference. Use a tool-capable model.
- macOS or Linux; on Windows use WSL for these shell commands.

Extract the included Pi source beside the course folder. The resulting layout is:

```
pi demo kit/
├── pi/                     official Pi checkout
└── 01-pi-sms/      classroom starter and extensions
```

## 1. Extract and build Pi once

From `pi demo kit/`:

```bash
tar -xzf 01-pi-sms/pi-source-7dc38ff0e.tar.gz
cd pi
npm ci --ignore-scripts
npm run build
cd ../01-pi-sms
```

The course extensions are checked against this Pi revision; avoid silently substituting a newer version during the tutorial.

## 2. Install the course's Python dependencies once

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 3. Configure your model once

```bash
python start.py --pi ../pi --login
```

Inside Pi use `/login` for a supported login provider, then `/model` to select the model. API-key providers can instead use their documented environment variable/configuration. See the official Pi README/provider documentation for your provider. Use your own credentials. The course does not depend on the instructor's gateway. Exit Pi when configured.

## 4. Check and begin

```bash
python start.py --check
python start.py
```

The check loads Pi and the extensions without asking the model anything. In the interactive Pi input box, enter:

```
/autoresearch Read TASK.txt and carry out the quality experiment.
```

Pi can now propose changes, ask the error analyst, evaluate the classifier and keep/discard candidates. The experiment allows seven measurements including the baseline. Results and hypotheses can differ with the chosen model; timings differ across machines. The checks are teaching constraints, not an operating-system security boundary.

## The three places to understand

- `project/`: clean starting task, SMS data, baseline `candidate.json`, evaluator and grader. **This is the data-science problem**, not a separate application to install.
- `support/`: bundled autoresearch, bounded subagent and course checks. Students do not need to edit this directory.
- `runs/<time>/project/`: the actual working experiment, created by the launcher. Pi edits its `candidate.json`; evaluation writes `feedback/`. The adjacent `evidence/` holds measured results and `pi-sessions/` holds the saved conversation.

The evaluator (`evaluate.py`) trains TF–IDF + logistic regression and measures FP/FN and time. The grader (`verify.py`) checks file integrity and acceptance limits. Autoresearch manages the experiment loop; it is **not** the grader.

## After the first experiment

- Read `runs/<time>/project/.auto/log.jsonl` and the adjacent `pi-sessions/` to inspect decisions.
- To open the optional speed phase in the **current Pi session**, enter `/research-phase speed`, then `/autoresearch Read TASK.txt and carry out the speed phase.` It preserves the earlier results and allows four measurements including a fresh reference. The current retained candidate must have a recorded evaluation.
- To start over without overwriting old runs: `python start.py --new`.
- `python start.py` reopens the current experiment folder in a new conversation. To continue the prior conversation as well, use Pi's `/resume` and select the saved session. Reopening a folder does not reset its measurement budget.
- In a new terminal, activate `.venv` before running these commands again.

Dataset attribution and extension provenance are in `SOURCE_NOTES.txt`.
