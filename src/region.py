
class Region:

    def __init__(self, region_id, name, temperature,humidity, wind, rainfall):

        self.region_id = region_id
        self.name = name

        self.temperature = temperature
        self.humidity = humidity
        self.wind = wind
        self.rainfall = rainfall

        self._risk_level = "Not Evaluated"
        self._risk_score = 0

    # Encapsulation: controlled access to risk level

    @property
    def risk_level(self):
        return self._risk_level

    @property
    def risk_score(self):
        return self._risk_score

    def update_environment(self, temperature, humidity,
                           wind, rainfall):

        if not 0 <= humidity <= 100:
            raise ValueError("Humidity must be between 0 and 100")

        if rainfall < 0 or wind < 0:
            raise ValueError("Wind and rainfall cannot be negative")

        self.temperature = temperature
        self.humidity = humidity
        self.wind = wind
        self.rainfall = rainfall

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
            "Risk Level": self.risk_level
        }
