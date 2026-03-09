from airflow.sdk import dag, task
from datetime import datetime

# // not recomended in moderen airflow so use auto xcom
@dag(
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False
)
def xcom_manual_dag():

    @task
    def first_task(**kwargs):
        ti = kwargs['ti']
        print('this is 1st task')
        extracted_data = {'data': [1, 2, 3]}
        ti.xcom_push(key='return_res', value=extracted_data)

    @task
    def second_task(**kwargs):
        ti = kwargs['ti']
        data = ti.xcom_pull(task_ids='first_task', key='return_res')

        print('this is 2nd task')

        transformed_data = [x * 2 for x in data['data']]
        ti.xcom_push(key='transformed', value=transformed_data)

    @task
    def third_task(**kwargs):
        ti = kwargs['ti']
        data = ti.xcom_pull(task_ids='second_task', key='transformed')

        print('this is 3rd task')
        print(f"Loaded data: {data}")

    first = first_task()
    second = second_task()
    third = third_task()

    first >> second >> third

xcom_manual_dag()