import joblib
import pandas as pd
# Load the model
model = joblib.load("model/model.pkl")
Model_version="1.0.0"

class_level = model.named_steps["classifier"].classes_.tolist()

def predict_output(user_input:dict):
    input_df=pd.DataFrame([user_input])
    predict_class=model.predict(input_df)[0]

    probability=model.predict_proba(input_df)[0]
    confidence=max(probability)

    class_prob=dict(zip(class_level,map(lambda p:round(p,4),probability)))
    
    return {
        "predict_category": str(predict_class),
        "confidence":round(confidence,4),
        "class_probabilities":class_prob
    }