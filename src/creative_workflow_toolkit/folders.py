"""Create a consistent folder structure for an audiovisual production.

This module only ever creates folders. It never deletes, moves, renames or
overwrites anything, so it is safe to run again on an existing project.
"""

import datetime
import re
import unicodedata
from pathlib import Path
from typing import List, Optional, Tuple

# Folders that contain other folders are created automatically.
# "{camera}" is replaced by one folder per camera.
TEMPLATE = (
    "01_Preproduction/Scripts",
    "01_Preproduction/Storyboards",
    "01_Preproduction/Moodboards",
    "01_Preproduction/Planning",
    "02_Production/Rushes/{camera}",
    "02_Production/Audio",
    "02_Production/Photos",
    "03_Postproduction/Project_Files",
    "03_Postproduction/Proxies",
    "03_Postproduction/Graphics",
    "03_Postproduction/Music",
    "03_Postproduction/Sound_Effects",
    "04_Exports/Drafts",
    "04_Exports/Masters",
    "05_Delivery",
    "06_Admin",
)

DEFAULT_CAMERAS = ("CAM_A",)


def clean_name(text: str) -> str:
    """Turn free text into a folder name that works on macOS, Windows and Linux.

    >>> clean_name("Été 2026 / Clip: Nuit")
    'Ete_2026_Clip_Nuit'
    """
    # Split accented letters into letter + accent, then drop the accents.
    decomposed = unicodedata.normalize("NFKD", text)
    without_accents = "".join(c for c in decomposed if not unicodedata.combining(c))
    # Every run of other characters (spaces, slashes, colons...) becomes one "_".
    cleaned = re.sub(r"[^\w-]+", "_", without_accents).strip("_-")
    if not cleaned:
        raise ValueError(f"{text!r} does not contain any usable letter or digit")
    return cleaned


def project_folder_name(
    name: str, client: Optional[str] = None, date: Optional[datetime.date] = None
) -> str:
    """Build a name that sorts by date, such as 2026-01-15_Nike_Summer_Film."""
    day = date or datetime.date.today()
    parts = [day.isoformat()]
    if client:
        parts.append(clean_name(client))
    parts.append(clean_name(name))
    return "_".join(parts)


def plan_folders(root: Path, cameras: Tuple[str, ...] = DEFAULT_CAMERAS) -> List[Path]:
    """List every folder of the project, parents first, without creating any."""
    camera_names = [clean_name(camera) for camera in cameras]
    planned = [root]
    for entry in TEMPLATE:
        names = camera_names if "{camera}" in entry else [""]
        for camera in names:
            current = root
            for part in entry.replace("{camera}", camera).split("/"):
                current = current / part
                if current not in planned:
                    planned.append(current)
    return planned


def create_folders(folders: List[Path]) -> List[Path]:
    """Create the missing folders and return only the ones that were created."""
    # Check everything first, so that a conflict never leaves a half-made project.
    for folder in folders:
        if folder.exists() and not folder.is_dir():
            raise FileExistsError(f"A file is in the way: {folder}")

    created = []
    for folder in folders:
        if not folder.exists():
            folder.mkdir()
            created.append(folder)
    return created
