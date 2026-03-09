from airflow.sdk import asset
import os

FILE_PATH = "/opt/airflow/logs/data/data_extract.txt"

@asset(
    schedule="@daily",
    uri=FILE_PATH,
    name="data_extract_asset",
    description="An asset representing extracted data",
)
def data_extract_asset():
    print("This is a data extract asset")

    data = "Sample extracted data"

    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)

    with open(FILE_PATH, "w") as f:
        f.write(data)

