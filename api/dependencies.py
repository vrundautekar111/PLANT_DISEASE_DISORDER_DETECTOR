
from functools import lru_cache
from src.prediction import PlantDiseasePredictor


@lru_cache(maxsize=1)
def get_predictor():
    return PlantDiseasePredictor()
