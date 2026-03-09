from airflow.sdk import dag, task
from datetime import datetime

@dag(
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False
)
def xcom_dag():

    @task.python
    def first_task():
        print('this is 1st task')
        extracted_data = {'data': [1, 2, 3]}
        return extracted_data

    @task.python
    def second_task(data):
        print('this is 2nd task')
        transformed_data = [x * 2 for x in data['data']]
        return transformed_data

    @task.python
    def third_task(data):
        print('this is 3rd task')
        load_data = data
        print(f"Loaded data: {load_data}")
        return load_data

    first = first_task()
    second = second_task(first)
    third = third_task(second)

xcom_dag()