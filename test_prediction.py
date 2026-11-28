import pandas as pd
from src.prediction import RiskPredictor

# Load dataset
df = pd.read_csv("data/forestfires.csv")

# Get one sample containing all required features
features = RiskPredictor.FEATURE_COLUMNS
sample = df.loc[0, features].to_dict()

# Load model
predictor = RiskPredictor()

# Make prediction
result = predictor.predict_burned_area(sample)

print("Predicted burned area:", round(result, 2), "hectares")