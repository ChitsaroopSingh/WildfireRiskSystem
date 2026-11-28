
import joblib
import pandas as pd
import numpy as np

from pathlib import Path


class RiskPredictor:

    FEATURE_COLUMNS = [
        "X", "Y", "month", "day",
        "FFMC", "DMC", "DC", "ISI",
        "temp", "RH", "wind", "rain"
    ]

    def __init__(self, model_path=None):

        if model_path is None:
            model_path = (
                Path(__file__).resolve().parent.parent
                / "models"
                / "wildfire_model.joblib"
            )

        self.model_path = Path(model_path)

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model not found: {self.model_path}"
            )

        self.model = joblib.load(self.model_path)

    def predict_burned_area(self, conditions):

        # Check for missing features
        missing = [
            feature for feature in self.FEATURE_COLUMNS
            if feature not in conditions
        ]

        if missing:
            raise ValueError(
                f"Missing input features: {missing}"
            )

        # Arrange input in the correct format
        input_data = pd.DataFrame(
            [[conditions[col] for col in self.FEATURE_COLUMNS]],
            columns=self.FEATURE_COLUMNS
        )

        # Model predicts log-transformed burned area
        prediction = self.model.predict(input_data)[0]

        # Convert back to hectares
        burned_area = np.expm1(prediction)

        return max(0.0, float(burned_area))
