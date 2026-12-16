# Run the GitHub demo with your own Superagent

You are the repository owner in this exercise. A separate GitHub account acts as the agent. The owner opens requests and reviews the proposed changes. The agent works in its own checkout and opens pull requests. Classroom numbers such as #2 are labels for the examples; use the numbers GitHub gives your repository.

## 1. Give the owner and the worker separate copies

On your own computer, sign into the GitHub CLI as the owner. From the extracted kit folder, create a new practice repository from the starter. Choose a new, unused directory and repository name. The holdout data stays on your computer.

```sh
gh auth login
mkdir -p "$HOME/src"
mkdir "$HOME/src/revenue-class-lab" &&
  cp -R 03-revenue/starter/. "$HOME/src/revenue-class-lab/"
cd "$HOME/src/revenue-class-lab"
git init -b main
git add .
git commit -m "Start the daily revenue lab"
gh repo create revenue-class-lab --private --source=. --remote=origin --push
```

In repository Settings, invite the agent account as a collaborator with write access. Accept the invitation as the agent. Enable GitHub Actions in the repo. If the first push cannot create the workflow file, grant the owner CLI permission for workflows and push again.

## 2. Connect Superagent to this repository

Use a separate OS account or a VM for the worker. The worker runs commands with that account’s file permissions. Keep the reviewer’s private data and personal credentials on the owner’s computer. Copy only the kit’s `02-harness-and-superagent` folder to the worker. The [pinned deployment guide](02-harness-and-superagent/docs/006-deployment.md) includes the exact account wrapper, configuration file, worktree command and troubleshooting steps.

1. Install Node 22.19+ (22.x) or Node 24, Git 2.32+, GitHub CLI 2.48+, Python 3.12/3.13, tmux and pnpm 11.7.0. In the deployment guide, follow **Accounts → Agent GitHub account** to create the `gh-agent` wrapper. Put its directory on PATH. Run `gh-agent api user --jq .login` and confirm it prints the agent username.
2. In the worker account run `gh-agent auth setup-git`. Clone the practice repo with `gh-agent repo clone OWNER/revenue-class-lab "$HOME/src/worker-revenue"` after creating `$HOME/src`. Use your real owner name. Set up a Python environment using the block below. The worker can use the environment’s Python from any Ticket checkout.
3. In the copied `02-harness-and-superagent` folder, run the second block below. The profile creation line is guarded because running it again would reset an existing profile.
4. For a fresh profile, copy `examples/profile.cordis.patch.yml` to the profile folder as `cordis.patch.yml`. Edit its `stateDir` to an absolute directory owned by the worker. For an existing profile, update its configuration in place. Run `scripts/dsh-superagent start`, open the printed local URL, and configure your own model provider in Harness. On first startup the service can report that it is waiting for setup.
5. In **Superagent → Settings**, set the GitHub Source to `OWNER/revenue-class-lab` and the absolute path to `gh-agent`. Under **Policy**, allow the owner’s GitHub username to request work. Under **Execution**, use the prepare command from the deployment guide, replacing **both** example clone paths with the absolute path to `worker-revenue`. Allow at least two workers for the concurrent exercise. Under **Prompts**, ask workers to use the venv’s absolute Python path, request review from the owner and leave PRs open. In **Overview**, check that setup is ready. Feishu is optional for this GitHub exercise.

```sh
python3 -m venv "$HOME/revenue-venv"
"$HOME/revenue-venv/bin/python" -m pip install -r "$HOME/src/worker-revenue/requirements.txt"
```

```sh
npm install -g @deepseek-ai/dsh@0.2.1-rc.3
pnpm install --frozen-lockfile
pnpm build
if [ ! -d "${DSH_HOME:-$HOME/.dsh}/profiles/superagent" ]; then
  dsh superagent --from-default-profile web --dump-config > /dev/null
fi
dsh plugin --profile superagent add "link:$PWD"
```

## 3. Create the first request and follow it into a PR

As the owner, open a **new GitHub Issue** titled “Daily revenue for 2026-10-30 is overcounted.” Paste the message below and replace `@YOUR-AGENT` with the agent’s username. A new Issue or new comment sends a notification. Editing a previously posted Issue body to add a mention can miss that notification.

> @YOUR-AGENT Please investigate why the daily revenue for October 30 is 20,100 cents when the expected total is 15,100. Fix the pipeline, add a regression test, run the full suite, and open a pull request for my review. Leave it open.

In **Trigger**, find the Issue. In **Execution**, open its Ticket and the worker Session to inspect the actions the worker recorded. On GitHub, open the resulting PR (classroom PR #2). Under **Files changed**, look for the event ID used to identify a replay. Read **Checks** to see which revision the tests ran on.

In that PR, choose **Files changed → Review changes → Request changes** and submit this follow-up as the owner:

> Please add a test for two real payments on the same order with the same time and amount (2,000 cents each) but different event IDs. Replay one event and verify the total is 4,000 cents. A test-only change is sufficient if the pipeline already handles this. Run the suite and leave the PR open.

Compare the Ticket ID on the Issue and the linked PR review. A review on the subscribed PR continues the same task. Look for a new commit on the existing PR and a test with the 4,000-cent assertion. In **Conversation**, read the actual response. A fresh run may use different wording.

## 4. Give the agent two independent tasks

For the classroom comparison, keep the first PR open and unmerged. As the owner open two new Issues in separate tabs. Submit both before waiting for either PR. The two requests can be accepted in either order.

**Issue A • Format integer cents for display** (classroom Issue #3 → PR #6)

> @YOUR-AGENT Please add format_cents(cents) in revenue/display.py. Return a string with two decimal places, so 2000 becomes "20.00", 5 becomes "0.05", and -5 becomes "-0.05". Add focused tests and open a separate PR for this Issue. Leave it open for review.

**Issue B • Count repeated payment event deliveries** (classroom Issue #4 → PR #5)

> @YOUR-AGENT Please add count_replays(event_ids) in revenue/replays.py. Count deliveries after the first occurrence of each event ID. For example, ["A", "B", "A", "A"] has two replays. Add focused tests and open a separate PR for this Issue. Leave it open for review.

Trace each Issue to its own Ticket, worker Session and PR. Compare the Session timestamps to see whether execution overlapped on your machine. Both tasks involve payments, but each requests a different change. To demonstrate continuation on one Ticket, follow the review in section 3.

**Read the checks on each PR.** Open the failing job and read the first failed assertion. In the classroom snapshots, each helper passed its own tests, while the revenue suite still reported the original overcount because the main branch lacked the first PR’s fix. The docs check passed. A red **Polling failed** label on a Trigger means the connector could not retrieve updates on that poll; a red **CI failed** label reports a GitHub check result.

## 5. Run the independent review on the exact proposed revision

On the owner’s computer, use the Python environment from the kit’s START HERE guide. From the kit folder, save its path, enter your owner checkout, and substitute the actual repair PR number below. Use a clean checkout for review.

```sh
kit_dir="$PWD"
. "$kit_dir/.venv/bin/activate"
cd "$HOME/src/revenue-class-lab"
gh pr checkout 2
git rev-parse HEAD
PYTHONPATH="$PWD" python -m pytest -q "$kit_dir/03-revenue/holdout/test_holdout.py"
```

Compare the printed commit with the latest commit in the PR. Read the tests and result before deciding whether to approve. To stop the live worker service, run `scripts/dsh-superagent stop` from the prototype folder on the worker machine.
