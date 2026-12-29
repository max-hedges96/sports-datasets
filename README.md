# dataset-importer
Used to locate, download/scrape, and transform datasets into 

## Install

Requires Python 3.11+.

    python3 -m venv .venv
    source .venv/bin/activate        # Mac/Linux
    .venv\Scripts\Activate.ps1       # Windows (PowerShell)
    pip install -e ".[dev]"

## Data Sources

| League | Source | Package |
|---|---|---|
| NBA | NBA.com stats API | [`nba_api`](https://pypi.org/project/nba-api/) |

Data is pulled on demand and saved under `data/` (git-ignored). Check each
source's terms of use before redistributing any data.

## Planned Sources

| League | Planned package |
|---|---|
| NFL | `nflreadpy` (nflverse) |
| MLB | `pybaseball` |
| Premier League | `soccerdata` |
| NHL | `sportsdataverse-py` |
| Multi-sport (alternative) | `sportsdataverse-py` |