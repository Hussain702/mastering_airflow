from airflow.sdk import dag , task
from pendulum import datetime
from airflow.timetables.interval import CronDataIntervalTimetable

@dag(
    schedule=CronDataIntervalTimetable("@daily",timezone="UTC"),
    start_date=datetime(year=2026, month=3, day=6),
    end_date=datetime(year=2026, month=3, day=9),
    catchup=True,
)

def incremental_load_dag():
    @task.python
    def icremental_load_task(**kwargs):
        print("This is an incremental load task")
        start_date = kwargs['data_interval_start']
        end_date = kwargs['data_interval_end']
        print(f"Processing data from {start_date} to {end_date}")


    @task.bash

    def load_data_task(**kwargs):
        print("This is a load data task")
       
        return f"echo Loading data from {{start_date}} to {{end_date}}" 



    task1 = icremental_load_task()
    task2 = load_data_task()
    task1 >> task2

incremental_load_dag()           