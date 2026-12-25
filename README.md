# Creative Workflow Toolkit

Small, safe command line tools for video editors, filmmakers, photographers
and creative studios.

The project is at an early stage. The first tool creates a clean, consistent
folder structure for a new production.

## Example

```bash
cwt new "Summer Film" --client "Acme" --cameras FX3 A7SIII --date 2026-01-15
```

```text
2026-01-15_Acme_Summer_Film
    01_Preproduction
        Scripts
        Storyboards
        Moodboards
        Planning
    02_Production
        Rushes
            FX3
            A7SIII
        Audio
        Photos
    03_Postproduction
        Project_Files
        Proxies
        Graphics
        Music
        Sound_Effects
    04_Exports
        Drafts
        Masters
    05_Delivery
    06_Admin
```

## Safe by design

- It only creates folders. It never deletes, moves or overwrites anything.
- Running it again on the same project only adds what is missing.
- `--dry-run` shows the result without creating anything.

## Installation on macOS

You need Python 3.9 or newer. Check with `python3 --version`.

[Download the project](../../archive/refs/heads/main.zip), unzip it, open the
Terminal in the unzipped folder, then run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
```

In a new Terminal window, go back to the folder and run
`source .venv/bin/activate` again before using `cwt`.

## Options

| Option | What it does |
| --- | --- |
| `--client NAME` | Adds the client to the folder name |
| `--cameras A B` | Creates one rushes folder per camera (default: `CAM_A`) |
| `--in FOLDER` | Creates the project there, for example `--in "/Volumes/My SSD"` |
| `--date YYYY-MM-DD` | Uses this date instead of today |
| `--dry-run` | Shows the folders without creating them |

Accents, spaces and special characters are replaced in folder names, so
projects can move between macOS, Windows and Linux.

## More

- [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)
- [MIT license](LICENSE)
