import os
from pathlib import Path
from modules.agent_tools import cleanup_old_static_files

def test_cleanup_old_static_files(tmp_path):
    old_file = tmp_path / "old.mp3"
    old_file.write_text("old")
    recent_file = tmp_path / "recent.mp3"
    recent_file.write_text("recent")

    os.utime(old_file, (1, 1))
    cleanup_old_static_files(tmp_path, suffix=".mp3", max_age_seconds=1)

    assert not old_file.exists()
    assert recent_file.exists()
