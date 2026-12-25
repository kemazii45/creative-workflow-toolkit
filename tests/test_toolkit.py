import datetime

import pytest

from creative_workflow_toolkit.cli import main
from creative_workflow_toolkit.folders import (
    clean_name,
    create_folders,
    plan_folders,
    project_folder_name,
)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Summer Film", "Summer_Film"),
        ("Été 2026 / Clip: Nuit", "Ete_2026_Clip_Nuit"),
        ("../../etc", "etc"),
        ("A7S III", "A7S_III"),
    ],
)
def test_clean_name(text, expected):
    assert clean_name(text) == expected


def test_clean_name_rejects_empty_names():
    with pytest.raises(ValueError):
        clean_name(" / ")


def test_project_folder_name():
    day = datetime.date(2026, 1, 15)
    assert project_folder_name("Film", "Acme", day) == "2026-01-15_Acme_Film"
    assert project_folder_name("Film", date=day) == "2026-01-15_Film"


def test_creates_one_folder_per_camera(tmp_path):
    root = tmp_path / "project"
    create_folders(plan_folders(root, ("FX3", "A7S III")))
    rushes = root / "02_Production" / "Rushes"
    assert sorted(p.name for p in rushes.iterdir()) == ["A7S_III", "FX3"]


def test_running_twice_keeps_existing_files(tmp_path):
    folders = plan_folders(tmp_path / "project")
    assert create_folders(folders) == folders
    clip = tmp_path / "project" / "02_Production" / "Audio" / "take1.wav"
    clip.write_bytes(b"sound")
    assert create_folders(folders) == []
    assert clip.read_bytes() == b"sound"


def test_conflict_creates_nothing(tmp_path):
    root = tmp_path / "project"
    root.mkdir()
    (root / "06_Admin").write_text("a file, not a folder")
    with pytest.raises(FileExistsError):
        create_folders(plan_folders(root))
    assert [p.name for p in root.iterdir()] == ["06_Admin"]


def test_cli_creates_project(tmp_path):
    args = ["new", "Film", "--in", str(tmp_path), "--date", "2026-01-15"]
    assert main(args) == 0
    assert (tmp_path / "2026-01-15_Film" / "05_Delivery").is_dir()


def test_cli_dry_run_creates_nothing(tmp_path):
    assert main(["new", "Film", "--in", str(tmp_path), "--dry-run"]) == 0
    assert list(tmp_path.iterdir()) == []


def test_cli_missing_location(tmp_path, capsys):
    assert main(["new", "Film", "--in", str(tmp_path / "unplugged")]) == 1
    assert "Folder not found" in capsys.readouterr().err
