# sec-audit-lite

Lightweight Python CLI and SQL toolkit for baseline security configuration checks and structured findings.

## Goals
- Provide simple, readable checks for Linux hosts, SQL/config hygiene, and developer environments.
- Document findings in a consistent format before scaling into automated pipelines.
- Serve as a public open-source foundation for future security and cloud utilities.

## Current Status
Early-stage v0.1 prototype. APIs, schemas, and check modules are actively evolving.

## Files
- `audit.py`: CLI runner for baseline checks and JSON/report output.
- `schema.sql`: SQLite/PostgreSQL table layout for storing audit runs and findings.
- `sample-config.json`: Sample configuration target for testing.

## Usage
```bash
python3 audit.py --target ./sample-config.json
```

## License
MIT
