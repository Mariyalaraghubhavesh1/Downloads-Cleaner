from pathlib import Path
import pytest
from cleaner import category_for, plan, organize

def test_category_is_case_insensitive():
    assert category_for(Path("PHOTO.JPG")) == "Images"
    assert category_for(Path("notes.pdf")) == "Documents"
    assert category_for(Path("mystery.xyz")) == "Other"

def test_plan_only_includes_files(tmp_path):
    (tmp_path / "a.pdf").write_text("x")
    (tmp_path / "folder").mkdir()
    moves = plan(tmp_path)
    assert len(moves) == 1
    assert moves[0][1].parent.name == "Documents"

def test_organize_moves_without_overwriting(tmp_path):
    source = tmp_path / "report.pdf"
    source.write_text("new")
    target_dir = tmp_path / "Documents"
    target_dir.mkdir()
    (target_dir / "report.pdf").write_text("old")
    moves = plan(tmp_path)
    assert organize(moves) == 1
    assert (target_dir / "report_1.pdf").read_text() == "new"
    assert (target_dir / "report.pdf").read_text() == "old"

def test_invalid_folder_raises(tmp_path):
    with pytest.raises(ValueError):
        plan(tmp_path / "missing")
