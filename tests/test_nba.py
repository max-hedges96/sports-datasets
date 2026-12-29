import pandas as pd

from sports_data.cleaning import standardize_columns
from sports_data.sources import nba


def test_standardize_columns_lowercases_names():
    df = pd.DataFrame({"PLAYER_NAME": ["A"], "PTS": [10.0]})
    result = standardize_columns(df)
    assert list(result.columns) == ["player_name", "pts"]
    assert list(df.columns) == ["PLAYER_NAME", "PTS"]


def test_fetch_player_stats_returns_dataframe(monkeypatch):
    class FakeEndpoint:
        def __init__(self, **kwargs):
            self.kwargs = kwargs

        def get_data_frames(self):
            return [pd.DataFrame({"PLAYER_NAME": ["A"]})]

    monkeypatch.setattr(
        nba.leaguedashplayerstats, "LeagueDashPlayerStats", FakeEndpoint
    )
    result = nba.fetch_player_stats(season="2024-25")
    assert result.shape == (1, 1)
