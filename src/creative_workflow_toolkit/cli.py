"""Command line interface: reads what you type and calls the right tool."""

import argparse
import datetime
import sys
from pathlib import Path
from typing import List, Optional

from . import __version__
from .folders import DEFAULT_CAMERAS, create_folders, plan_folders, project_folder_name


def parse_date(text: str) -> datetime.date:
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"{text!r} is not a valid date, use YYYY-MM-DD"
        ) from None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cwt", description="Tools for audiovisual professionals."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    new = commands.add_parser("new", help="create the folders of a new production")
    new.add_argument("name", help='project name, for example "Summer Film"')
    new.add_argument("--client", help="client name, added to the folder name")
    new.add_argument("--date", type=parse_date, help="YYYY-MM-DD (default: today)")
    new.add_argument(
        "--in",
        dest="location",
        type=Path,
        default=Path("."),
        metavar="FOLDER",
        help="existing folder or drive to create the project in (default: here)",
    )
    new.add_argument(
        "--cameras",
        nargs="+",
        default=list(DEFAULT_CAMERAS),
        metavar="CAMERA",
        help="one rushes folder per camera, for example: FX3 A7SIII",
    )
    new.add_argument(
        "--dry-run", action="store_true", help="show the folders without creating them"
    )
    return parser


def print_tree(folders: List[Path]) -> None:
    root = folders[0]
    print(root)
    for folder in folders[1:]:
        depth = len(folder.relative_to(root).parts)
        print("    " * depth + folder.name)


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        location = args.location.expanduser()
        # A missing location usually means a typo or an unplugged drive.
        if not location.is_dir():
            raise FileNotFoundError(f"Folder not found: {location}")
        root = location / project_folder_name(args.name, args.client, args.date)
        folders = plan_folders(root, tuple(args.cameras))
        if args.dry_run:
            print_tree(folders)
            print("\nDry run: nothing was created.")
            return 0
        created = create_folders(folders)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print_tree(folders)
    print(f"\n{len(created)} created, {len(folders) - len(created)} already there.")
    return 0
