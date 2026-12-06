# sqlite-sentry

Read-only SQLite health check: runs `integrity_check`, reports foreign-key violations, and summarizes tables, row counts and indexes.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![SQLite](https://img.shields.io/badge/SQLite-built--in-lightgrey) ![MIT](https://img.shields.io/badge/license-MIT-green)

![Database](assets/db.svg)

## Run
```bash
python3 main.py ./app.db
python3 main.py --self-test
```
Exit codes: 0 healthy, 1 findings, 2 input/database error. Opens the file read-only. Counting rows scans tables.

## Contributing
Add fixtures for foreign keys, unusual identifiers and large tables. Keep audit operations read-only.

## License
MIT — see [LICENSE](LICENSE).
