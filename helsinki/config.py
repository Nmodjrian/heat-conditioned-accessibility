"""Shared paths and parameters for the Helsinki heat-conditioned accessibility workflow.

Every notebook in helsinki/notebooks/ imports this file, so a value changed here
changes everywhere. Items marked DECIDE are placeholders, not decisions.
"""
from pathlib import Path

# --- Paths -----------------------------------------------------------------
HELSINKI_ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = HELSINKI_ROOT.parent

DATA = HELSINKI_ROOT / "data"
RAW = DATA / "raw"
INTERIM = DATA / "interim"
PROCESSED = DATA / "processed"

# Personal data. Never committed (see .gitignore); only aggregates leave here.
TRAJ_RAW = DATA / "trajectories" / "raw"
TRAJ_INTERIM = DATA / "trajectories" / "interim"

OUTPUTS = HELSINKI_ROOT / "outputs"
FIGURES = HELSINKI_ROOT / "figures"          # figures used by helsinki/index.qmd
QUARTO_ASSETS = PROCESSED / "quarto_assets"  # tables and text for the Quarto page

SOLWEIG_DIR = INTERIM / "solweig"
SCENARIO_DIR = OUTPUTS / "thermal_scenarios"


def ensure_dirs():
    """Create every project folder that does not exist yet."""
    for folder in [RAW, INTERIM, PROCESSED, TRAJ_RAW, TRAJ_INTERIM,
                   OUTPUTS, FIGURES, QUARTO_ASSETS, SOLWEIG_DIR, SCENARIO_DIR]:
        folder.mkdir(parents=True, exist_ok=True)


# --- Study area ------------------------------------------------------------
CITY = "Helsinki"
TIMEZONE = "Europe/Helsinki"
TARGET_CRS = "EPSG:3067"  # ETRS-TM35FIN, metric, national standard

# The analysis area is HSL fare zone A. Origins and results are limited to it.
STUDY_ZONE = "A"

# Data (walking network, urban form, SOLWEIG) is prepared for zone A plus this buffer,
# so that every route starting inside zone A stays inside the modelled area:
# 600 s at 1.4 m/s is 840 m, rounded up.
DOMAIN_BUFFER_M = 1_000

# Urban form and SOLWEIG are processed in square tiles of this size.
TILE_SIZE_M = 2_000
RESOLUTION_M = 5

# The pilot tile is the tile containing this point (Kaisaniemi, next to the weather station).
# DECIDE: move it if another part of zone A is a better first test.
PILOT_LAT, PILOT_LON = 60.1756, 24.9414

# --- Thermal scenarios -----------------------------------------------------
# DECIDE: restrict to the period covered by the mobility and trajectory data.
START_DATE = "2025-06-01"
END_DATE = "2025-08-31"
ANCHOR_DATE = None          # DECIDE: "2025-07-25" is the hottest day and Toronto's anchor date
ANALYSIS_HOUR = 15          # Toronto value; consider hourly runs at 60°N
N_HOT_DAYS = 6
HOT_QUANTILE = 0.90
MATCH_WINDOW_DAYS = 28

# --- Thermal impedance -----------------------------------------------------
WALK_SPEED_MS = 1.4
THRESHOLD_C = 32.0                      # Toronto reference, kept for comparability
THRESHOLDS = [26.0, 30.0, 32.0, 34.0]   # 26 added: UTCI moderate heat stress
LAMBDA = 0.05                           # sensitivity value until estimated (notebook 11)
LAMBDAS = [0.01, 0.025, 0.05, 0.075, 0.10]

# --- Accessibility ---------------------------------------------------------
BUDGET_S = 600.0
N_ORIGINS = 50
