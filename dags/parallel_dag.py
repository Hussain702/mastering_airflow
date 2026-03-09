from airflow.sdk import dag, task
from datetime import datetime


@dag(
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False
)
def parallel_dag():

    @task
    def first_task(**kwargs):
        ti = kwargs['ti']
        print('this is 1st task')
        extracted_data = {'api_data': [1, 2, 3],
                          'db_data': [4, 5, 6]}
        ti.xcom_push(key='return_res', value=extracted_data)

    @task
    def api_task(**kwargs):
        ti = kwargs['ti']
        api_data = ti.xcom_pull(task_ids='first_task', key='return_res')['api_data']

        print('this is 2nd task')

        transformed_data = [x * 2 for x in api_data]
        ti.xcom_push(key='transformed', value=transformed_data)
    @task
    def db_task(**kwargs):
        ti = kwargs['ti']
        db_data = ti.xcom_pull(task_ids='first_task', key='return_res')['db_data']

        print('this is 3rd task')

        transformed_data = [x * 2 for x in db_data]
        ti.xcom_push(key='transformed', value=transformed_data)    

    @task
    def third_task(**kwargs):
        ti = kwargs['ti']
        db_data = ti.xcom_pull(task_ids='db_task', key='transformed')
        api_data = ti.xcom_pull(task_ids='api_task', key='transformed')

        print('this is 3rd task')
        return f" echo Loaded data: api_data={api_data}, db_data={db_data}"

    first = first_task()
    second = api_task()
    third = db_task()
    fourth = third_task()

    first >> [second, third] >> fourth

parallel_dag()