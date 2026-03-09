from airflow.sdk import dag, task
from datetime import datetime
from pendulum import datetime

@dag(
    start_date=datetime(year=2024, month=1, day=1,tz='UTC'),
    schedule="@daily",
    catchup=False,
    is_paused_upon_creation=False
)
def branch_dag():

    @task
    def first_task(**kwargs):
        ti = kwargs['ti']
        print('this is 1st task')
        extracted_data = {'api_data': [1, 2, 3],
                          'db_data': [4, 5, 6],
                          'weekend_flag': True}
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
    @task.branch
    def branch_task(**kwargs):
        ti = kwargs['ti']
        weekend_flag = ti.xcom_pull(task_ids='first_task', key='return_res')['weekend_flag']

        print('this is 4th task')

        if weekend_flag:
            return 'third_task'
        else:
            return 'no_load_task'
    @task.bash
    def third_task(**kwargs):
        ti = kwargs['ti']
        db_data = ti.xcom_pull(task_ids='db_task', key='transformed')
        api_data = ti.xcom_pull(task_ids='api_task', key='transformed')

        print('this is 3rd task')
        return f" echo Loaded data: api_data={api_data}, db_data={db_data}"
    @task.bash
    def no_load_task():
        print('this is no load task')
        return " echo No data loaded due to weekend flag being True"    

    first = first_task()
    second = api_task()
    third = db_task()
    fourth = third_task()
    branch = branch_task()
    no_load = no_load_task()

    first >> [second, third] >> branch >> [fourth, no_load]

branch_dag()