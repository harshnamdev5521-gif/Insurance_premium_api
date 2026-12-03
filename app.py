from fastapi import FastAPI
from fastapi.responses import JSONResponse
from Schema.user_input import UserInputData
from model.predict import predict_output,model,Model_version
from Schema.predict_response import Predict_response

app=FastAPI()

@app.get("/")
def home():
    return {"message":"insurance premium prediction api"}

@app.get("/health")
def health_check():
    return {"status":"OK",
    "version":Model_version,
    "model_loaded":model is not None
    }


@app.post("/predict",response_model=Predict_response)
def predict(data:UserInputData):
   user_input ={
            "bmi":data.bmi,
            "age_group":data.age_group,
            "life_risk":data.life_risk,
            "income_lpa":data.income_lpa,
            "occupation":data.occupation,
            "city_tier":data.city_tier
            }
            
   try:
    prediction=predict_output(user_input)
    return JSONResponse(status_code=200,content={"predictive response is": str (prediction)})
   except Exception as e:
    return JSONResponse(status_code=500,content={"error":str(e)})