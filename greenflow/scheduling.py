import numpy as np

class EnhancedCarbonAwareScheduler:
    """
    Decides when to execute tasks based on both current and forecasted carbon intensity.
    """
    def __init__(self, high_threshold=150, low_threshold=100):
        """
        Initializes the scheduler with intensity thresholds.

        Args:
            high_threshold (int): gCO2/kWh level considered high.
            low_threshold (int): gCO2/kWh level considered low enough to run jobs.
        """
        self.high_threshold = high_threshold
        self.low_threshold = low_threshold

    def get_scheduling_decision(self, current_intensity, forecast):
        """
        Analyzes current and forecasted carbon intensity to make a scheduling decision.

        Args:
            current_intensity (float): The current grid carbon intensity.
            forecast (np.array): An array of forecasted intensity values for future hours.

        Returns:
            tuple: A decision string ('RUN_NOW', 'WAIT', 'DEFER') and a reason string.
        """
        # 1. If the current intensity is already very low, run the task immediately.
        if current_intensity <= self.low_threshold:
            return ('RUN_NOW', f"Current intensity ({current_intensity:.1f} gCO2/kWh) is below the threshold. Executing task.")

        # 2. Check if the forecast predicts a greener window soon.
        try:
            min_future_intensity = np.min(forecast)
            if min_future_intensity < self.low_threshold:
                # Find how many hours to wait for the best predicted window.
                wait_hours = np.argmin(forecast) + 1
                return ('WAIT', f"A greener window is predicted in {wait_hours} hour(s) with intensity {min_future_intensity:.1f} gCO2/kWh. Waiting.")
        except (ValueError, IndexError):
            # This handles cases where the forecast might be empty or invalid.
            pass

        # 3. If current intensity is high and no clean window is forecasted, defer the task.
        if current_intensity > self.high_threshold:
             return ('DEFER', f"Current intensity ({current_intensity:.1f} gCO2/kWh) is high, and no low-carbon window is forecasted. Deferring task.")

        # 4. If current intensity is moderate and no better window is coming, run now to avoid delays.
        return ('RUN_NOW', f"Current intensity ({current_intensity:.1f} gCO2/kWh) is acceptable, and no significantly better window is forecasted. Executing task.")