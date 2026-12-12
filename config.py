
from pathlib import Path

# Main project directory
ROOT_DIR = Path(__file__).resolve().parent

# Dataset directories
DATASET_DIR = ROOT_DIR / "dataset"
RAW_DATA_DIR = DATASET_DIR / "raw"

TRAIN_DIR = DATASET_DIR / "train"
VALIDATION_DIR = DATASET_DIR / "validation"
TEST_DIR = DATASET_DIR / "test"

# Model directory
MODEL_DIR = ROOT_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "plant_disease_model.keras"
CLASS_NAMES_PATH = MODEL_DIR / "class_names.json"
TRAINING_HISTORY_PATH = MODEL_DIR / "training_history.json"

# Image configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32

# Training configuration
EPOCHS = 15
RANDOM_SEED = 42
LEARNING_RATE = 0.0001

# Dataset configuration
NUM_CHANNELS = 3

# Database
DATABASE_DIR = ROOT_DIR / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "floraai.db"

# Assets
ASSETS_DIR = ROOT_DIR / "assets"
STYLE_PATH = ASSETS_DIR / "style.css"
