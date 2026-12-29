"""NBA source: pulls stats from NBA.com through the nba_api package."""

import pandas as pd
from nba_api.stats.endpoints import leaguedashplayerstats, leaguedashteamstats

DEFAULT_SEASON = "2025-26"


def fetch_player_stats(
    season: str = DEFAULT_SEASON,
    season_type: str = "Regular Season",
    per_mode: str = "PerGame",
    timeout: int = 30,
) -> pd.DataFrame:
    """Return league-wide player stats for one season."""
    endpoint = leaguedashplayerstats.LeagueDashPlayerStats(
        season=season,
        season_type_all_star=season_type,
        per_mode_detailed=per_mode,
        timeout=timeout,
    )
    return endpoint.get_data_frames()[0]


def fetch_team_stats(
    season: str = DEFAULT_SEASON,
    season_type: str = "Regular Season",
    per_mode: str = "PerGame",
    timeout: int = 30,
) -> pd.DataFrame:
    """Return league-wide team stats for one season."""
    endpoint = leaguedashteamstats.LeagueDashTeamStats(
        season=season,
        season_type_all_star=season_type,
        per_mode_detailed=per_mode,
        timeout=timeout,
    )
    return endpoint.get_data_frames()[0]
