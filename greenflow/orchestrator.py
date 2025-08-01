# Inside the GreenFlowOrchestrator class
# ...

    def run_pipeline(self):
        """
        Executes the GreenFlow pipeline with enhanced scheduling.
        """
        print("\n--- Starting GreenFlow Pipeline Run ---")

        # 1. Ingest Data (using your location: Toronto, ON, Canada)
        env_data = self.ingestor.fetch_environmental_data(country='Canada')
        if "error" in env_data:
            print(env_data["error"])
            return
        
        current_intensity = env_data["grid_carbon_intensity"]
        print(f"✅ Step 1: Data Ingested. Current Carbon Intensity for {env_data['country']} ({env_data['year']}) is {current_intensity:.1f} gCO2/kWh.")

        # 2. Forecast Carbon Intensity
        # The SARIMAX results you provided confirm this step is working.
        future_intensity_forecast = self.forecaster.predict_hours_ahead(steps=24)
        print(f"✅ Step 2: Forecast Generated. Predicted intensities for the next 24 hours: {future_intensity_forecast}")

        # 3. Make a Scheduling Decision
        decision, reason = self.scheduler.get_scheduling_decision(current_intensity, future_intensity_forecast)
        print(f"✅ Step 3: Scheduling Decision is '{decision}'. Reason: {reason}")

        # 4. Execute Next Steps Based on Decision
        if decision == 'RUN_NOW':
            print("➡️ Proceeding to Step 4: Model Training & Optimization.")
            # This is where you would call the model training and emissions tracking functions.
            # self.tracker.train_model_with_tracking(self.model_optimizer)
        elif decision == 'WAIT':
            print("➡️ Pipeline will pause and re-evaluate at the next interval.")
        elif decision == 'DEFER':
            print("➡️ Task deferred. Will check again later.")
        
        print("--- Run Complete ---")