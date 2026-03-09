from airflow.sdk import dag, task

@dag
def operators_dag():

    @task.python
    def first_task():
        print('this is 1st task')

    @task.python
    def second_task():
        print('this is 2nd task')

    @task.python
    def third_task():
        print('this is 3rd task')

    @task.bash
    def bash_task():
        return "echo 'This is bash task running'"

    first = first_task()
    second = second_task()
    third = third_task()
    bashtask = bash_task()

    first >> second >> third >> bashtask

operators_dag()