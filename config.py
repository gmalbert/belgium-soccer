"""League-owned configuration for a thin Pitch Oracle consumer."""

from dataclasses import replace
from pitch_oracle_core import ThemeConfig, get_league_config


# Replace with any key in pitch_oracle_core.BUILTIN_LEAGUES.
LEAGUE_CONFIG = replace(
    get_league_config("belgium"),
    theme=ThemeConfig(
        primary="#8f6b00",
        primary_dark="#5c4600",
        sidebar="#f6f4ee",
        page="#ffffff",
        border="#e2ddce",
        muted="#64748b",
    ),
)
