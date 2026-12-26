# STUCK_FAILURES.md

*Written by Sentinel — BLOCK-tier violations.*

## [BLOCK] P0-hardcoded-local-path
- **Location:** `config/roots.yaml:3`
- **Detail:** pattern matched: - "/home/user/projects"
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-04-23T15:58:16.247015+00:00

## [BLOCK] P1-py-parse-check
- **Location:** `overmind/core/orchestrator.py:1`
- **Detail:** invalid non-printable character U+FEFF at line 1, col 1
- **Fix hint:** open overmind/core/orchestrator.py at line 1 and fix the syntax error; reproduce locally with `python -m py_compile overmind/core/orchestrator.py`
- **Source:** lessons.md#python-module-test-collection-traps
- **When:** 2026-04-23T15:58:20.989479+00:00

## [BLOCK] P1-py-parse-check
- **Location:** `overmind/runners/codex_runner.py:1`
- **Detail:** invalid non-printable character U+FEFF at line 1, col 1
- **Fix hint:** open overmind/runners/codex_runner.py at line 1 and fix the syntax error; reproduce locally with `python -m py_compile overmind/runners/codex_runner.py`
- **Source:** lessons.md#python-module-test-collection-traps
- **When:** 2026-04-23T15:58:20.989479+00:00

## [BLOCK] P1-py-parse-check
- **Location:** `overmind/runners/protocols.py:1`
- **Detail:** invalid non-printable character U+FEFF at line 1, col 1
- **Fix hint:** open overmind/runners/protocols.py at line 1 and fix the syntax error; reproduce locally with `python -m py_compile overmind/runners/protocols.py`
- **Source:** lessons.md#python-module-test-collection-traps
- **When:** 2026-04-23T15:58:20.989479+00:00

## [BLOCK] P0-hardcoded-local-path
- **Location:** `config/roots.yaml:3`
- **Detail:** pattern matched: - "/home/user/projects"
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-04-23T16:32:29.370564+00:00

## [BLOCK] P1-py-parse-check
- **Location:** `overmind/core/orchestrator.py:1`
- **Detail:** invalid non-printable character U+FEFF at line 1, col 1
- **Fix hint:** open overmind/core/orchestrator.py at line 1 and fix the syntax error; reproduce locally with `python -m py_compile overmind/core/orchestrator.py`
- **Source:** lessons.md#python-module-test-collection-traps
- **When:** 2026-04-23T16:32:30.724815+00:00

## [BLOCK] P1-py-parse-check
- **Location:** `overmind/runners/codex_runner.py:1`
- **Detail:** invalid non-printable character U+FEFF at line 1, col 1
- **Fix hint:** open overmind/runners/codex_runner.py at line 1 and fix the syntax error; reproduce locally with `python -m py_compile overmind/runners/codex_runner.py`
- **Source:** lessons.md#python-module-test-collection-traps
- **When:** 2026-04-23T16:32:30.724815+00:00

## [BLOCK] P1-py-parse-check
- **Location:** `overmind/runners/protocols.py:1`
- **Detail:** invalid non-printable character U+FEFF at line 1, col 1
- **Fix hint:** open overmind/runners/protocols.py at line 1 and fix the syntax error; reproduce locally with `python -m py_compile overmind/runners/protocols.py`
- **Source:** lessons.md#python-module-test-collection-traps
- **When:** 2026-04-23T16:32:30.724815+00:00

## [BLOCK] P0-hardcoded-local-path
- **Location:** `CONTRIBUTING.md:48`
- **Detail:** pattern matched: - [ ] No hardcoded local paths (`C:\Users\...`, `/home/<user>/...`) in
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-05-28T08:29:10.922396+00:00

## [BLOCK] P0-hardcoded-local-path
- **Location:** `.github/PULL_REQUEST_TEMPLATE.md:24`
- **Detail:** pattern matched: (`C:\Users\...`, `/home/<user>/...`)
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-05-28T08:29:11.062180+00:00

## [BLOCK] P0-hardcoded-local-path
- **Location:** `overmind/verification/verifier.py:49`
- **Detail:** pattern matched: f"$ {command}\n\nSTDOUT:\n{stdout}\n\nSTDERR:\n{stderr}",
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-12-26T23:13:51.472413+00:00

## [BLOCK] P0-hardcoded-local-path
- **Location:** `overmind/verification/verifier.py:49`
- **Detail:** pattern matched: f"$ {command}\n\nSTDOUT:\n{stdout}\n\nSTDERR:\n{stderr}",
- **Fix hint:** Replace absolute paths with relative paths, config-driven roots, or environment variables. Use candidate-root discovery for data snapshots.

- **Source:** lessons.md#code-quality
- **When:** 2026-12-26T23:32:27.123349+00:00
