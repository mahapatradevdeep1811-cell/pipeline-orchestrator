import time
from datetime import datetime
from typing import Callable, List
from dataclasses import dataclass, field

@dataclass
class Task:
    name: str
    func: Callable
    args: list = field(default_factory=list)
    retries: int = 2
    depends_on: List[str] = field(default_factory=list)

@dataclass
class TaskRun:
    name: str
    status: str
    duration: float
    error: str = ""

class DAGOrchestrator:
    """Simple DAG orchestrator with retry logic and dependency resolution."""

    def __init__(self, dag_name: str):
        self.dag_name = dag_name
        self.tasks = {}
        self.task_runs = []

    def add_task(self, task: Task):
        self.tasks[task.name] = task

    def _run_task(self, task: Task, context: dict) -> any:
        """Run a single task with retry logic."""
        for attempt in range(1, task.retries + 2):
            try:
                start = time.time()
                # Inject previous task result if needed
                if task.args and task.args[0] == "__context__":
                    dep = task.depends_on[0]
                    result = task.func(context[dep])
                else:
                    result = task.func(*task.args)

                elapsed = round(time.time() - start, 2)
                self.task_runs.append(TaskRun(task.name, "SUCCESS", elapsed))
                return result

            except Exception as e:
                if attempt <= task.retries:
                    print(f"    [RETRY {attempt}] {task.name} failed: {e}. Retrying...")
                    time.sleep(1)
                else:
                    elapsed = round(time.time() - start, 2)
                    self.task_runs.append(TaskRun(task.name, "FAILED", elapsed, str(e)))
                    raise

    def run(self) -> dict:
        """Execute all tasks in dependency order."""
        print(f"\n{'='*45}")
        print(f"  DAG: {self.dag_name}")
        print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*45}")

        context = {}
        for name, task in self.tasks.items():
            print(f"\n>> Task: {name}")
            context[name] = self._run_task(task, context)

        self._print_summary()
        return context

    def _print_summary(self):
        print(f"\n{'='*45}")
        print(f"  DAG EXECUTION SUMMARY")
        print(f"{'='*45}")
        total = sum(r.duration for r in self.task_runs)
        for r in self.task_runs:
            icon = "OK" if r.status == "SUCCESS" else "!!"
            print(f"  [{icon}] {r.name:<25} {r.duration}s")
        print(f"{'='*45}")
        print(f"  Total time: {round(total, 2)}s")
        print(f"{'='*45}\n")
