import logging
import subprocess
import sys
import os

# Create logs folder if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Pipeline stages
scripts = [
    "src/data_inspection.py",
    "src/data_cleaning.py",
    "src/data_quality.py",
    "src/data_analysis.py",
    "src/pipeline_summary.py",
    "src/load_data.py",
    "src/create_customer_summary.py"
]

logging.info("Customer 360 Data Pipeline Started")

try:
    for script in scripts:
        logging.info(f"Running: {script}")

        print(f"\nRunning {script}...")

        subprocess.run(
            [sys.executable, script],
            check=True
        )

        logging.info(f"Completed: {script}")
        print(f"Completed: {script}")

    logging.info("Customer 360 Data Pipeline Completed Successfully!")

    print("\n========== PIPELINE COMPLETED SUCCESSFULLY ==========")

except subprocess.CalledProcessError as error:
    logging.error(f"Pipeline failed: {error}")
    print("\nPIPELINE FAILED! Check logs/pipeline.log")

except Exception as error:
    logging.exception("Unexpected pipeline error")
    print(f"\nUNEXPECTED ERROR: {error}")