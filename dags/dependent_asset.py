from airflow.sdk import asset
from assets import data_extract_asset
import os

FILE_PATH = "/opt/airflow/logs/data/data_process.txt"

@asset(
    schedule=data_extract_asset,
    uri=FILE_PATH,
    name="data_process_asset",
    description="An asset representing processed data",
)
def data_process_asset():
    print("This is a data process asset")

    data = "Sample processed data"

    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)

    with open(FILE_PATH, "w") as f:
        f.write(data)

