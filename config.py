"""League-owned configuration for a thin Pitch Oracle consumer."""

from dataclasses import replace
from pitch_oracle_core import ThemeConfig, get_league_config


# Open-Meteo needs one coordinate per home ground. Covers every team in the
# upcoming-fixture slate (under its model name) plus recent top-flight clubs
# so forecast coverage survives promotion cycles.
STADIUM_COORDINATES = {
    "Anderlecht": (50.8417, 4.3047),        # Lotto Park, Brussels
    "Antwerp": (51.2081, 4.4231),            # Bosuilstadion, Deurne
    "Beerschot VA": (51.1936, 4.3950),      # Olympisch Stadion, Antwerp
    "Cercle Brugge": (51.1867, 3.1597),     # Jan Breydelstadion, Brugge
    "Club Brugge": (51.1867, 3.1597),       # Jan Breydelstadion, Brugge
    "Charleroi": (50.4108, 4.4417),         # Stade du Pays de Charleroi
    "Dender": (50.8894, 4.0678),            # Denderleeuw
    "Genk": (50.9903, 5.5250),              # Cegeka Arena, Genk
    "Gent": (51.0228, 3.7089),              # Planet Group Arena, Ghent
    "Kortrijk": (50.8278, 3.2639),          # Guldensporenstadion, Kortrijk
    "Leuven": (50.8792, 4.7128),            # Den Dreef, Leuven (model name)
    "Oud-Heverlee Leuven": (50.8792, 4.7128),  # Den Dreef (historical name)
    "Lommel SK": (51.2264, 5.3114),         # Soeverein Stadion, Lommel
    "Mechelen": (51.0275, 4.4772),          # AFAS-stadion, Mechelen
    "RAAL La Louviere": (50.4767, 4.2136),  # Stade du Tivoli, La Louvière
    "St. Gilloise": (50.8028, 4.3467),      # Stade Joseph Marien, Brussels
    "St. Truiden": (50.8156, 5.1869),       # DAVO Stayen, Sint-Truiden (model name)
    "St Truiden": (50.8156, 5.1869),        # DAVO Stayen (historical name)
    "Standard": (50.6239, 5.4169),           # Stade Maurice Dufrasne, Liège
    "Westerlo": (51.0875, 4.9078),          # Het Kuipje, Westerlo
    # Historical / recent top-flight clubs
    "Beveren": (51.2103, 4.2606),           # Freethiel, Beveren
    "Eupen": (50.6256, 6.0392),             # Kehrwegstadion, Eupen
    "Oostende": (51.2164, 2.9206),          # Albertparkstadion, Ostend
    "RWD Molenbeek": (50.8536, 4.3175),     # Edmond Machtens, Brussels
    "Seraing": (50.6097, 6.0297),           # Stade de la Niverolle, Seraing
    "Waregem": (50.8892, 3.4322),           # Regenboogstadion, Waregem
}


# Replace with any key in pitch_oracle_core.BUILTIN_LEAGUES.
LEAGUE_CONFIG = replace(
    get_league_config("belgium"),
    stadium_coordinates=STADIUM_COORDINATES,
    theme=ThemeConfig(
        primary="#8f6b00",
        primary_dark="#5c4600",
        sidebar="#f6f4ee",
        page="#ffffff",
        border="#e2ddce",
        muted="#64748b",
    ),
)
