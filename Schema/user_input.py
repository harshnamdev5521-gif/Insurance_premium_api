from pydantic import BaseModel,Field,computed_field,field_validator
from typing import List, Optional,Literal,Annotated
import pandas as pd
from config.city_tier import tier_1,tier_2

#pydantic model for input data validation
class UserInputData(BaseModel):
    age:Annotated[int,Field(...,gt=0,lt=100,description="Age of the user")]
    weight:Annotated[float,Field(...,gt=0,lt=200,description="Weight of the user in kg")]
    height:Annotated[float,Field(...,gt=0,lt=2.5,description="Height of the user in cm")]
    city:Annotated[str,Field(...,description="City of the user")]
    income_lpa:Annotated[float,Field(...,gt=0,description="Annual income of the user in lakhs")]
    smoker:Annotated[bool,Field(...,description="Whether the user smokes or not")]
    occupation:Annotated[Literal['unemployed', 'government_job', 'business_owner', 'retired'],Field(...,description="Occupation of the user")]

    @field_validator("city")
    @classmethod
    def city_case(cls,v:str) -> str:
        v=v.strip().title()
        return v
    @computed_field
    @property
    def bmi(self)->float:
        return self.weight/(self.height**2)

    @computed_field
    @property
    def life_risk(self)->str:
        if self.smoker and self.bmi>30:
             return "high"
        elif self.smoker and self.bmi>27:
             return "medium"
        else:
             return "low"

    @computed_field
    @property       
    def age_group(self)->str:
        if self.age<20:
            return "teen"
        if self.age<30:
            return "adult"
        elif self.age<60:
            return "middle age"
        else:
            return "old"

    @computed_field 
    @property
    def city_tier(self)->int:
        if self.city in tier_1:
            return 1
        elif self.city in tier_2:
            return 2
        else:
            return 3