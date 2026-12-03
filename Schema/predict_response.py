# output pydantic data validation

from pydantic import BaseModel,Field
from typing import List ,Dict

class Predict_response(BaseModel):
    predict_category:str=Field(...,description="the premium prediction category",examples=["High"])
    confidence:float=Field(...,description="model confidence score for the predicted vlass (range:0 to 1)",examples=[0.832])
    class_probabilities:Dict[str,float]=Field(...,description="probability distributin of all classes ",
    examples=[{"low": 0.2, "high": 0.5, "medium": 0.3}])
