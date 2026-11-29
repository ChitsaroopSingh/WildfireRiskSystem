
class Region:

    def __init__(self, region_id, name, temperature,humidity, wind, rainfall):
        self._validate_environment(humidity, wind, rainfall)
        self.region_id = region_id
        self.name = name

        self.temperature = temperature
        self.humidity = humidity
        self.wind = wind
        self.rainfall = rainfall

        self._risk_level = "Not Evaluated"
        self._risk_score = 0

        self.predicted_burned_area = None
        self.prediction_status = "Not Predicted"
        self.calculate_risk()

    # Encapsulation: controlled access to risk level

    @property
    def risk_level(self):
        return self._risk_level

    @property
    def risk_score(self):
        return self._risk_score

    def update_environment(self, temperature, humidity,
                           wind, rainfall):

        self._validate_environment(humidity, wind, rainfall)

        self.temperature = temperature
        self.humidity = humidity
        self.wind = wind
        self.rainfall = rainfall

        self.calculate_risk()

    @staticmethod
    def _validate_environment(humidity, wind, rainfall):

        if not 0 <= humidity <= 100:
            raise ValueError("Humidity must be between 0 and 100")

        if rainfall < 0 or wind < 0:
            raise ValueError("Wind and rainfall cannot be negative")

    def update_risk(self, score, level):

        if not 0 <= score <= 100:
            raise ValueError("Risk score must be between 0 and 100")

        self._risk_score = score
        self._risk_level = level

    def get_region_info(self):

        return {
            "ID": self.region_id,
            "Name": self.name,
            "Temperature": self.temperature,
            "Humidity": self.humidity,
            "Wind": self.wind,
            "Rainfall": self.rainfall,
            "Risk Score": self.risk_score,
            "Risk Level": self.risk_level,
            "Predicted Burned Area": self.predicted_burned_area,
            "Prediction Status": self.prediction_status
        }

    def update_prediction(self, burned_area):

        if burned_area < 0:
            raise ValueError("Burned area cannot be negative")

        self.predicted_burned_area = burned_area
        self.prediction_status = "Predicted"

    def calculate_risk(self):
        score = 0
        score += min(max((self.temperature - 10) / 30, 0), 1) * 35
        score += (1 - self.humidity / 100) * 30
        score += min(self.wind / 20, 1) * 20
        score += max(0, 1 - self.rainfall / 10) * 15

        if score >= 70:
            level = "High"
        elif score >= 40:
            level = "Medium"
        else:
            level = "Low"

        self.update_risk(round(score), level)
