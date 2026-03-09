from airflow.sdk import dag, task

@dag
def second_orchestrator():

    @task.python
    def first_task():
        print('this is ist task')

    @task.python
    def second_task():
        print('this is 2nd task')

    @task.python
    def third_task():
        print('this is 3rd task')        

    first=first_task()
    second=second_task()
    third=third_task()

    first >> second >> third

second_orchestrator()        