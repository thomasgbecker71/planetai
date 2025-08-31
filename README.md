# planetai

Copyright becker & partner consulting gmbh, 2025

## Overview

planetai is a Python library following strict coding guidelines and best practices for maintainability, testability, and enterprise architecture.

## Project Structure

- `src/` — Source code of the library
- `data/` — Data files
- `scrum/` — User stories and scrum artifacts
- `tests/` — Unit and integration tests
- `scripts/` — Example and utility scripts

## Coding Guidelines

See `coding_guidelines.md` for detailed rules. All code must comply with these guidelines.

## Getting Started

1. Install dependencies: `pip install -r requirements.txt`
2. Develop in the `src/` folder.
3. Run tests: `pytest tests/`

---

For more information, see the documentation in each folder and the coding guidelines.


## Sample Scripts




## exposing IDA-Server to Internet
cloudflared tunnel --url http://localhost:8006
## -> see URL whwere to connect to


cloudflared tunnel --config /dev/null --url https://localhost:8006 \
  --origin-server-name planetai.de \
  --http-host-header planetai.de \
  --no-tls-verify