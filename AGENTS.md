# Home Assistant Blueprint Repository Instructions

## Scope

These instructions apply to this repository and its subdirectories.

## Project structure

- Store automation blueprints under `blueprints/automation/`.
- Keep each blueprint self-contained in its YAML file.
- Keep user-facing documentation in `README.md` and release notes in `CHANGELOG.md`.
- Use English for blueprint metadata, input labels, descriptions, README content, and changelog entries.

## Blueprint rules

- Use valid Home Assistant blueprint YAML with two-space indentation.
- Declare every input explicitly and reference it with `!input` or a defined variable.
- Use selectors that restrict users to compatible devices and entities whenever possible.
- Set an accurate `author` and `homeassistant.min_version`.
- Do not add `source_url`; Home Assistant records the import URL automatically.
- Treat entity states, attributes, unavailable entities, unknown values, and empty selections as untrusted input.
- Preserve manual device changes unless the blueprint explicitly documents otherwise.
- Make automation concurrency explicit with `mode`, `max`, and `max_exceeded` when relevant.

## Jinja and runtime behavior

- Guard numeric conversions with `is_number`.
- Handle missing entities and missing attributes safely.
- Consider startup, reloads, restarts, retriggers, stale values, and simultaneous triggers.
- Keep delays, waits, and loops bounded and terminable.
- Avoid unnecessary polling; prefer state/event triggers and use periodic checks only when justified.

## Documentation and releases

- Keep README behavior synchronized with the blueprint.
- Keep the current release version in the blueprint metadata and `CHANGELOG.md`.
- Use semantic versioning; the initial public release uses `0.1.0` when appropriate.
- Before a release, review inputs, defaults, selectors, runtime branches, documentation, and tests.

## Change workflow

1. Inspect the current implementation and documentation.
2. Identify concrete problems and propose a focused change.
3. Apply only the approved scope.
4. Validate YAML, inputs, runtime branches, documentation, and the diff.
5. Distinguish static checks from tests requiring a real Home Assistant instance.
6. Suggest a Conventional Commit message.

Do not create, amend, or push Git commits unless explicitly requested.

## Review checklist

- YAML parses successfully.
- Every `!input` is declared and every declared input is intentionally used.
- Selectors, defaults, and units match the expected Home Assistant types.
- Empty, unavailable, unknown, stale, and simultaneous-trigger cases are safe.
- Manual device changes behave as documented.
- The README and changelog match the implementation.
- No generated files, credentials, personal entity IDs, or installation-specific data are committed.
