
from pydantic import BaseModel
from typing import List


class PredictionItem(BaseModel):
    disease: str
    confidence: float


class PredictionResponse(BaseModel):
    disease: str
    confidence: float
    top_predictions: List[PredictionItem]
