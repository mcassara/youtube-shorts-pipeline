# Verticals Quality + Affordable Defaults Pass 1 Implementation Plan

> For Hermes: implement this plan in a tight first pass focused on quality, trust, and low-cost usability.

Goal: Make the repo easier to trust and use by fixing the highest-friction quality issues discovered during inspection.

Architecture: Keep the existing package layout and provider abstraction. Improve compatibility and reliability at the edges instead of doing a broad refactor. Focus on changes that improve first-run UX, keep the cheap path obvious, and reduce doc/code drift.

Tech Stack: Python 3.10+, argparse CLI, pytest, ffmpeg/Whisper integrations, GitHub Actions-friendly test workflow.

---

## Scope for Pass 1

1. CLI/docs alignment
   - Support `--topic` as an alias for `--news` so the README examples actually work.
   - Update help text and README examples to stop contradicting the implementation.

2. Caption test reliability
   - Fix ASS highlight color formatting so generated captions match expected tag output and avoid confusing format drift.

3. Draft-generation test stability
   - Update tests to patch the current abstraction (`call_llm`) instead of stale implementation detail (`_call_claude`).
   - Preserve provider-agnostic behavior.

4. Affordable-quality messaging
   - Tighten README language around the low-cost path: Ollama + Edge TTS + Pexels / cheap providers.
   - Keep claims grounded in files that actually exist.

---

## Task 1: Add CLI compatibility alias

Objective: Allow users to run the documented `--topic` flag without breaking older `--news` usage.

Files:
- Modify: `verticals/__main__.py`
- Test: manual CLI help check via `python3 -m verticals --help` and subcommand help

Steps:
1. Add `--topic` as an argparse alias for both `draft` and `run`.
2. Normalize parsed args after parsing so `args.news` is populated from `args.topic` when needed.
3. Update error/help text from `--news or --discover required` to mention `--topic` too.
4. Verify with:
   - `python3 -m verticals run --help`
   - `python3 -m verticals draft --help`

Expected outcome:
- Both `--news` and `--topic` work.
- README quickstart command is valid.

## Task 2: Fix ASS highlight color output

Objective: Make generated ASS tags deterministic and aligned with test expectations.

Files:
- Modify: `verticals/captions.py`
- Test: `tests/test_captions.py`

Steps:
1. Adjust the color conversion helper/path so default yellow produces `\c&H00FFFF&`.
2. Keep custom hex input support intact.
3. Run the targeted caption tests.

Expected outcome:
- Caption generation still works.
- Color formatting is stable and tests pass.

## Task 3: Update stale draft tests to current abstraction

Objective: Make tests reflect the current provider abstraction instead of a removed implementation detail.

Files:
- Modify: `tests/test_draft.py`
- Read for context: `verticals/draft.py`, `verticals/llm.py`

Steps:
1. Change mocks from `verticals.draft._call_claude` to `verticals.draft.call_llm`.
2. Keep research mocking intact.
3. Preserve assertions that verify prompt construction and output sanitization.
4. Run targeted draft tests.

Expected outcome:
- Tests validate behavior, not a deleted helper.
- The code remains provider-agnostic.

## Task 4: Reduce README trust debt

Objective: Remove the most visible mismatches between README and repo contents.

Files:
- Modify: `README.md`

Steps:
1. Update command examples to show `--topic` consistently.
2. Soft-qualify or remove claims about missing files/features (UI, Docker, notebook) unless present.
3. Make the affordable path explicit and realistic.
4. Keep the README aspirational but not misleading.

Expected outcome:
- A new user can follow the README without immediately tripping over contradictions.

## Task 5: Verify and publish branch

Objective: Confirm the first pass improved trust and usability.

Files:
- No code changes required unless verification reveals regressions.

Steps:
1. Run `python3 -m pytest -q`.
2. Run `python3 -m py_compile verticals/*.py verticals/topics/*.py`.
3. Check CLI help output.
4. Commit changes with a conventional message.
5. Push branch to fork remote.

Expected outcome:
- Green tests.
- Working branch on fork ready for PR or further development.

---

## What comes after Pass 1

If Pass 1 is green, the next best improvements for your goal (quality at affordable price) are:

1. Add a real “budget mode” preset command or config.
2. Add smoke tests for `--topic`, cheap providers, and dry-run flows.
3. Add provider fallback order for low-cost generation.
4. Add caching/reuse of research and assets to avoid re-paying for repeated attempts.
5. Add a simple local web UI only after docs and tests are honest.
