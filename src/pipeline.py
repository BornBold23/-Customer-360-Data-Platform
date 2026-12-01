
import subprocess
import sys
import logging

# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

pipeline_stages = [
    "src/data_inspection.py",
    "src/data_cleaning.py",
    "src/data_quality.py",
    "src/data_analysis.py"
]

print("\n========== CUSTOMER 360 DATA PIPELINE ==========")

logging.info("Customer 360 Data Pipeline Started")

try:
    for stage in pipeline_stages:

        print(f"\nRunning: {stage}")
        logging.info(f"Running: {stage}")

        subprocess.run(
            [sys.executable, stage],
            check=True
        )

        print(f"Completed: {stage}")
        logging.info(f"Completed: {stage}")

    print("\n========== PIPELINE COMPLETED SUCCESSFULLY ==========")
    logging.info("Customer 360 Data Pipeline Completed Successfully")

except subprocess.CalledProcessError as error:

    print(f"\nPipeline Failed: {error}")
    logging.error(f"Pipeline Failed: {error}")

