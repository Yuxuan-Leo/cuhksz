#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
node node_modules/vitest/vitest.mjs run tests/runtime.spec.ts tests/runtime-concurrency.spec.ts tests/followups.spec.ts tests/core-engine.spec.ts -t 'relays an explicit member mention|assesses a proactive observation|keeps a listed member|records worker reports, binds|keeps its progress internal|asks a question where|retries a ticket that reported failed'
