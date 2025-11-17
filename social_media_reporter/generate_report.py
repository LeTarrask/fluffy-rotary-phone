# social_media_reporter/generate_report.py
from src.data_collection import main_collector

def main():
    """
    Main function to generate social media reports.
    """
    print("Starting social media report generation process...")

    # NOTE: Metricool API is currently disabled. The focus is on direct platform APIs.
    # Step 1: Collect and store data
    main_collector.run_collection()

    # TODO:
    # 2. Process and analyze data from the database
    # 3. Generate PDF report from the processed data

    print("Report generation process complete.")

if __name__ == "__main__":
    # Ensure this script can find the 'src' module
    # This is a simple approach for a local script. For a more robust
    # application, consider a proper package installation.
    import sys
    import os
    sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

    main()
