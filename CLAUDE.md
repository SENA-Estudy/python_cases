# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

"Casos reales en Python" — a single self-contained static HTML page (`index.html`, all UI text in Spanish) with 12 business-scenario Python exercises for learners. Each case walks through situation → root-cause analysis ("5 porqués") → business rules → a browser-run Python editor with automated tests. There is no build system, package manager, linter, or test runner; the page was saved from a browser (`<!-- saved from url=... -->`), and `index_files/css2` is just the cached Google Fonts stylesheet (Rubik, Nunito Sans, JetBrains Mono).

## Running

Open `index.html` directly in a browser, or serve the folder (e.g. `python3 -m http.server`). Internet access is required: Brython 3.14.3 (`brython.min.js` + `brython_stdlib.js`) is lazy-loaded from jsDelivr on first run, and fonts come from Google.

## Architecture (all inside `index.html`)

- **`<style>`** — CSS custom properties for light/dark themes (`prefers-color-scheme` plus `data-theme` override).
- **`<script type="text/plain" id="py-pre">`** — the Python harness run by Brython. It redirects stdout/stderr to `window.pyOut`, disables `input()`, `exec`s the learner's code (`window.pyCode`) in a namespace, reports the error line, then, if `window.pyTests` is set, `eval`s each test expression and compares with the expected value (exact equality for str/list/bool/None, `abs(diff) < 0.005` for numbers), returning results via `window.pyResult`.
- **Main `<script>`** (IIFE):
  - `DATA` — one long JSON line with three maps keyed by case id: `sol` (reference solution), `tests` (`[expression, expected_repr]` pairs, both Python source strings), `start` (starter code).
  - `CASES` — array of case metadata (`id, sec, lv` ∈ Básico/Intermedio/Avanzado, `t, fn, s, sint, pq, raiz, reglas, ent, sal, borde, pista`). After the array, `DATA` is merged into each case by `id`.
  - State `S` (`f` analysis fields, `code`, `done`, `tries`, `nombre`) persisted to `localStorage` under key `casos-reales-python-v1` (debounced `save()`). Renaming case ids or changing the state shape breaks saved progress unless the key is bumped.
  - `renderGrid()` (filterable board + progress), `makeEditor()` (textarea editor with gutter, Tab/auto-indent, Ctrl+Enter to test), `openCase()` (modal; reference solution unlocks after all tests pass or 3 test attempts), and the export dialog that builds a plain-text summary of the learner's answers.

## Learner workspace (`caso_*/` folders)

Alongside the page, the learner keeps one folder per case they've worked (`caso_uno/`, `caso_dos/`, …), each holding `caso_<n>.py` plus screenshots of the case statement (`parte_uno.png`, `parte_dos.png`). Each `.py` follows the same layout: `# SINTOMA` and `# RAIZ` comment blocks (in Spanish), then the case function with the algorithm steps as its docstring, then a `print(...)` call to try it. Run one with `python3 caso_uno/caso_uno.py`. The folder names don't match page case ids, which are short strings like `horas` or `clave`. To match a file to a page case, use the function name, which is the case's `fn`. Return strings must match the case rules exactly (accents, dashes), because the page's tests compare with exact equality.

## Adding or changing a case

A case needs matching entries in **both** `CASES` (metadata) and all three `DATA` maps (`sol`, `tests`, `start`) under the same `id`. The starter code must define the function named in `fn`. To verify a reference solution against its tests outside the browser, extract the `sol` string and `tests` pairs and run them with CPython using the same comparison rules as the `py-pre` harness — but remember the real runtime is Brython, so avoid stdlib modules or features Brython lacks.
