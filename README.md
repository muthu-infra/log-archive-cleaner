# log-archive-cleaner

Small Python CLI utility that bundles `.log`/`.txt` files into a timestamped zip archive, removes archived source files (unless `--dry-run` is set), and writes a JSON run report.

## Quick Run
```bash
python -m src.log_cleaner --source sample_logs --output archive_out --dry-run
pytest