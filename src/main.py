from .orchestrator import DAGOrchestrator, Task
from tasks.extract import extract_sales_data
from tasks.transform import transform_sales_data
from tasks.validate import validate_output
from tasks.load import load_to_warehouse
from tasks.notify import send_notification

def build_dag() -> DAGOrchestrator:
    dag = DAGOrchestrator("sales_pipeline_v1")

    dag.add_task(Task(
        name="extract",
        func=extract_sales_data,
        args=[500],
        retries=2
    ))
    dag.add_task(Task(
        name="transform",
        func=transform_sales_data,
        args=["__context__"],
        depends_on=["extract"],
        retries=2
    ))
    dag.add_task(Task(
        name="validate",
        func=validate_output,
        args=["__context__"],
        depends_on=["transform"],
        retries=1
    ))
    dag.add_task(Task(
        name="load",
        func=load_to_warehouse,
        args=["__context__"],
        depends_on=["transform"],
        retries=2
    ))
    dag.add_task(Task(
        name="notify",
        func=lambda: send_notification(
            dag.tasks["validate"].func("data/processed/sales_summary.csv"),
            {"rows_loaded": 0, "regions": []}
        ),
        args=[],
        retries=1
    ))
    return dag

if __name__ == "__main__":
    dag = build_dag()
    dag.run()