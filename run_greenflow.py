from greenflow.orchestrator import GreenFlowOrchestrator
import time

def main():
    """
    Main execution script for the GreenFlow AI Orchestrator.
    Acts as an invisible green scheduler. [cite: 248]
    """
    orchestrator = GreenFlowOrchestrator()
    
    # Simulate running the pipeline periodically (e.g., once every 5 minutes)
    while True:
        print("\n--- Starting GreenFlow Pipeline Run ---")
        orchestrator.run_pipeline()
        print("--- Run Complete. Waiting for next cycle. ---")
        time.sleep(300) # Wait 5 minutes

if __name__ == "__main__":
    main()