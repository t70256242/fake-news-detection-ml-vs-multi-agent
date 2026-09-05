from pathlib import Path

# ==========================
# Project Root
# ==========================

ROOT_DIR = Path(__file__).resolve().parent

# ==========================
# Data
# ==========================

DATA_DIR = ROOT_DIR / "data"

RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
INTERIM_DATA_DIR = DATA_DIR / "interim"

# ==========================
# Models
# ==========================

MODELS_DIR = ROOT_DIR / "models"

TRAINED_MODELS_DIR = MODELS_DIR / "trained"
VECTORIZERS_DIR = MODELS_DIR / "vectorizers"

# ==========================
# Reports
# ==========================

REPORTS_DIR = ROOT_DIR / "reports"

FIGURES_DIR = REPORTS_DIR / "figures"
TABLES_DIR = REPORTS_DIR / "tables"

# ==========================
# Dataset
# ==========================

DATASET_FILENAME = "fake_news.csv"

DATASET_PATH = RAW_DATA_DIR / DATASET_FILENAME

# ==========================
# Train/Test Split
# ==========================

TEST_SIZE = 0.2

RANDOM_STATE = 42

# ==========================
# NLP
# ==========================

LANGUAGE_MODEL = "en_core_web_sm"

# ==========================
# Labels
# ==========================

LABEL_COLUMN = "label"

TEXT_COLUMN = "text"

# ==========================
# Reports
# ==========================

REPORTS_DIR = ROOT_DIR / "reports"

EDA_REPORTS_DIR = REPORTS_DIR / "eda"

EXPERIMENTS_DIR = REPORTS_DIR / "experiments"

# ==========================
# Create Directories
# ==========================

DIRECTORIES = [

    DATA_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    INTERIM_DATA_DIR,

    MODELS_DIR,
    TRAINED_MODELS_DIR,
    VECTORIZERS_DIR,

    REPORTS_DIR,
    FIGURES_DIR,
    TABLES_DIR,
    EDA_REPORTS_DIR,
    EXPERIMENTS_DIR

]

for directory in DIRECTORIES:
    directory.mkdir(parents=True, exist_ok=True)
    
