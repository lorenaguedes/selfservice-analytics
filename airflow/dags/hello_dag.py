import pendulum
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="hello_dag",
    description="DAG Hello World!",
    schedule=None,
    start_date=pendulum.datetime(2026,1,1,tz="America/Sao_Paulo"),
    catchup=False,
    tags=["hello","world"]
) as dag:
    task1 = BashOperator(task_id='task-1', bash_command="sleep 3")
    task2 = BashOperator(task_id='task-2', bash_command="echo Hello DAG!!!")
    task3 = BashOperator(task_id='task-3', bash_command="sleep 5")    
    task4 = BashOperator(task_id='task-4', bash_command="exit 0")  
    task1 >> task2 >> task3 >> task4

    task4 = BashOperator(task_id='task-4', bash_command="exit 1", retries=3)