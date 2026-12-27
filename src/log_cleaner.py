from __future__ import annotations

import argparse
import json
import zipfile
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass
class RunReport:
    source_dir: str
    archive_path: str
    dry_run: bool
    archived_files: list[str]
    skipped_files: list[str]
    generated_at: str


def archive_logs(
    source_dir: Path,
    output_dir: Path,
    extensions: tuple[str, ...] = (".log", ".txt"),
    dry_run: bool = False,
) -> RunReport:
    if not source_dir.exists() or not source_dir.is_dir():
        raise FileNotFoundError(f"Source directory not found: {source_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    archive_path = output_dir / f"logs_{stamp}.zip"

    archived: list[str] = []
    skipped: list[str] = []

    files = sorted(p for p in source_dir.iterdir() if p.is_file())
    for file_path in files:
        if file_path.suffix.lower() in extensions:
            archived.append(file_path.name)
        else:
            skipped.append(file_path.name)

    if not dry_run and archived:
        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for name in archived:
                zf.write(source_dir / name, arcname=name)
            for name in archived:
                (source_dir / name).unlink()

    report = RunReport(
        source_dir=str(source_dir),
        archive_path=str(archive_path) if (archived and not dry_run) else "",
        dry_run=dry_run,
        archived_files=archived,
        skipped_files=skipped,
        generated_at=datetime.now(timezone.utc).isoformat(),
    )

    report_path = output_dir / f"report_{stamp}.json"
    report_path.write_text(json.dumps(asdict(report), indent=2), encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Archive log files into a zip bundle.")
    parser.add_argument("--source", type=Path, default=Path("sample_logs"))
    parser.add_argument("--output", type=Path, default=Path("archive_out"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    report = archive_logs(args.source, args.output, dry_run=args.dry_run)
    print(json.dumps(asdict(report), indent=2))


if __name__ == "__main__":
    main()