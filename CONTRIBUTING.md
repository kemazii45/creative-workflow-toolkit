# Contributing

You do not need to write code to help. Describing how you organize your
productions, or what wastes your time, is already useful: open an issue.

## Working on the code

Run these commands from the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install ".[dev]"
python -m pytest
```

Before opening a pull request:

1. Keep it to one change.
2. Add a test for any new behavior.
3. Check that all tests pass.

## The rule that matters most

These tools run next to irreplaceable footage. Code must never delete or
overwrite a user's file. Anything that changes files needs a `--dry-run` option.
