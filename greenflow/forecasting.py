import numpy as np
from statsmodels.tsa.arima.model import ARIMA

class Forecaster:
    """
    Uses time-series models (e.g., ARIMA) to predict future grid carbon intensity. [cite: 23]
    """
    def __init__(self):
        # Generate synthetic hourly carbon intensity data for the past 100 hours [cite: 143]
        np.random.seed(0) [cite: 143]
        hours = np.arange(100) [cite: 144]
        self.past_intensity = 100 + 10 * np.sin(2 * np.pi * hours / 24) + np.random.randn(100) * 5 [cite: 145, 146]

    def predict_hours_ahead(self, steps=10):
        """
        Fits an ARIMA model and forecasts the next N hours. [cite: 151, 153]
        """
        # Fit ARIMA model (p=2, d=1, q=2) [cite: 147]
        model = ARIMA(self.past_intensity, order=(2, 1, 2)) [cite: 148]
        model_fit = model.fit() [cite: 149]

        # Forecast the next 'steps' hours [cite: 153]
        forecast = model_fit.forecast(steps=steps) [cite: 153]
        return np.round(forecast, 1)