# Testing — stocksTUI Enhanced

Release baseline: **v1.0.5-enhanced / package 1.0.5**.

## Prepare a development environment

From the repository root, with Python 3.10 or newer:

```bash
./install.sh --dev
```

The installer prefers an existing `.venv`, then `venv`, otherwise creates
`.venv`. Commands below assume `.venv`; substitute `venv` if that was selected.
It does not replace an existing pipx/global launcher by default.

For the recorded Linux/Python 3.14 environment, the constraints file can be used
with an already activated development environment:

```bash
python -m pip install -c requirements/requirements.txt -e '.[dev]'
```

These constraints record the validated environment, not a portable lockfile for
all operating systems or Python versions. CI resolves the project dependencies
separately on each supported Python version.

## Run the release checks

```bash
./run_tests.sh
.venv/bin/python -m mypy stockstui
.venv/bin/python -m ruff check stockstui tests --select=E9,F63,F7,F82
bash -n install.sh run_tests.sh
git diff --check
```

`run_tests.sh` discovers the complete unittest suite, measures statement and
branch coverage, and enforces the **80% combined coverage threshold** from
`pyproject.toml`. Test or coverage failures return a nonzero status. The script
sets temporary XDG configuration, cache and data directories plus temporary
Hypothesis storage, and does not install or upgrade dependencies.

To select the interpreter explicitly:

```bash
STOCKSTUI_PYTHON=/path/to/python ./run_tests.sh
```

`./run_tests.sh --no-coverage` is available for diagnostics; it does not satisfy
the release coverage gate. The Ruff check above is the critical syntax/undefined
name check, not an assertion that every optional style rule passes.

## Targeted and live tests

For a focused regression check:

```bash
.venv/bin/python -m unittest -v tests.test_parser tests.test_quote_time
```

Live API checks are skipped by default. To include them in the full isolated
runner, explicitly opt in:

```bash
RUN_LIVE_TESTS=1 ./run_tests.sh
```

This makes real provider requests and depends on network access, provider uptime
and rate limits. A live failure needs investigation; it is not automatically a
local application defect. Normal tests use synthetic data and mocked providers.
GitHub Actions runs the normal suite in a Linux network namespace without
external connectivity.

## Verified release baseline

- [Release CI](https://github.com/mlundev/stockstui-enhanced/actions/runs/46640262186)
  passed on Linux with Python 3.10–3.14. The pinned Linux/Python 3.14 job
  reported **936 tests**, including two skipped opt-in live tests, and **92.28%**
  combined statement and branch coverage. The dependency audit passed.
- A separate Apple Silicon macOS run verified the published wheel's basic CLI
  commands and tested the tagged source on Python 3.14.10.
- A separate WSL2 smoke test verified the published wheel's checksum,
  installation and basic CLI commands.

See [VALIDATION.md](VALIDATION.md#version-105) for release provenance, exact
environments and what the platform checks covered. Earlier release results
are recorded in the same document. See [STABILITY.md](STABILITY.md) for the
detailed audit history.
