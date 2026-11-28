# Contributing

## Branches

Keep `main` stable. Create short-lived branches from the latest `main`:

```text
main
├── feature/cicids-...
├── feature/zeek-...
├── feature/network-...
├── feature/visualization-...
├── fix/...
└── docs/...
```

Do not push ordinary development directly to `main`.

## Pull Requests

Submit every contribution through a Pull Request. Reference its Issue using `Closes #123` or `Refs #123`; describe changes, validation, and impact on other components. Keep changes focused and reasonably small. Request at least one review where repository permissions allow. Resolve conflicts deliberately and do not merge until applicable checks pass.

## Changes and data

Use descriptive commit messages (for example, `docs: clarify Zeek dataset inspection`). Test relevant changes before submitting and record what you ran. Do not commit raw/processed datasets, packet captures, model binaries, credentials, or generated experiment output. Document data provenance and licensing without copying restricted data into Git.

## Feature and research work

Coordinate feature names, semantics, units, types, labels, and extraction constraints through `docs/feature_dictionary/`. Dataset mappings must be evidenced by inspecting the actual source. Keep the CICIDS and Zeek prototypes independent until the team documents an integration decision.

## Local setup

Use Python 3.10+ and a virtual environment. The root `requirements.txt` is intentionally minimal at this research stage. Components may document additional dependencies when selected.
