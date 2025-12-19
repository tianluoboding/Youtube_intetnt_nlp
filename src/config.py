"""Configuration settings for the YouTube Intent NLP project."""
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent.parent

# Data paths
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Raw data files
VIDEOS_RAW = RAW_DATA_DIR / "USvideos.csv"
COMMENTS_RAW = RAW_DATA_DIR / "UScomments.csv"
CATEGORY_JSON = RAW_DATA_DIR / "US_category_id.json"

# Interim data files
VIDEOS_CLEAN = INTERIM_DATA_DIR / "videos_clean.parquet"
COMMENTS_CLEAN = INTERIM_DATA_DIR / "comments_clean.parquet"
MERGED_DATA = INTERIM_DATA_DIR / "merged.parquet"
LABELED_SAMPLE = INTERIM_DATA_DIR / "labeled_sample.parquet"

# Processed data files
TRAIN_DATA = PROCESSED_DATA_DIR / "train.parquet"
TEST_DATA = PROCESSED_DATA_DIR / "test.parquet"
LABEL_MAP = PROCESSED_DATA_DIR / "label_map.json"

# Output paths
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
MODELS_DIR = OUTPUTS_DIR / "models"
TABLES_DIR = OUTPUTS_DIR / "tables"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"

# Label schema
LABELS = {
    0: "BUY_INTENT",
    1: "PRICE_INQUIRY", 
    2: "COMPARISON",
    3: "SKEPTICISM",
    4: "HYPE_SOCIAL"
}

LABEL_TO_ID = {v: k for k, v in LABELS.items()}

# Labeling keywords
INTENT_KEYWORDS = {
    "BUY_INTENT": ["buy", "bought", "order", "link", "where can i get", "purchase"],
    "PRICE_INQUIRY": ["price", "how much", "cost", "expensive", "cheap", "worth"],
    "COMPARISON": ["better than", "vs", "versus", "compared to", "which one"],
    "SKEPTICISM": ["scam", "fake", "real?", "legit", "actually work", "doubt"],
    "HYPE_SOCIAL": ["fire", "🔥", "lit", "amazing", "trending", "viral", "W"]
}

# Text cleaning
MIN_COMMENT_LENGTH = 4
FILLER_WORDS = {"hi", "first", "nice", "lol", "lmao", "hey", "hello"}

# Model settings
TFIDF_PARAMS = {
    "ngram_range": (1, 2),
    "min_df": 3,
    "max_df": 0.95,
    "max_features": 10000
}

MINILM_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Sampling
LABELING_SAMPLE_SIZE = 5000
TRAIN_TEST_SPLIT = 0.8
RANDOM_STATE = 42
