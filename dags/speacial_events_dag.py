from airflow.decorators import dag, task
from pendulum import datetime
from airflow.timetables.events import EventsTimetable

special_events = EventsTimetable(
    event_dates=[
        datetime(year=2024, month=12, day=25, tz='UTC'),
        datetime(year=2025, month=1, day=1, tz='UTC'),
        datetime(year=2025, month=2, day=14, tz='UTC'),
    ]
)
@dag(
    schedule=special_events,
    start_date=datetime(2024, 1, 1, tz='UTC'),
    catchup=True,
    is_paused_upon_creation=False
)
def special_events_dag():

    @task
    def special_event_task(**kwargs):
        print("This is a special event task")
        event_date = kwargs["data_interval_start"]
        print(f"Processing special event on {event_date}")

    special_event_task()

special_events_dag()