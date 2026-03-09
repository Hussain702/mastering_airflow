from dag_orchestrator_1 import first_orchestrator
from dag_orchestrator_2 import second_orchestrator
from airflow.sdk import dag, task

@dag

def parent_orchestrator():
    @task.python
    def f1_orchestrator():
        first_orchestrator()
    @task.python
    def f2_orchestrator():
        second_orchestrator()   


    f1 = f1_orchestrator()
    f2 = f2_orchestrator()
    f1 >> f2
parent_orchestrator()    