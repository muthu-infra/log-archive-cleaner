from pathlib import Path
from src.log_cleaner import archive_logs


def test_dry_run_does_not_delete_files(tmp_path: Path) -> None:
    src = tmp_path / "logs"
    out = tmp_path / "out"
    src.mkdir()
    sample = src / "app.log"
    sample.write_text("hello", encoding="utf-8")

    report = archive_logs(src, out, dry_run=True)

    assert report.archived_files == ["app.log"]
    assert sample.exists()