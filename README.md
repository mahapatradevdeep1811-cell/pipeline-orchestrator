# Pipeline Orchestrator

A lightweight DAG (Directed Acyclic Graph) orchestrator for managing data pipeline workflows with dependency resolution, retry logic, and task execution tracking.

## Project Structure

```
pipeline-orchestrator/
├── dags/                      # DAG definitions
│   ├── __init__.py
│   ├── sales_pipeline_dag.py  # Sales pipeline definition
│   └── validation_dag.py      # Validation pipeline definition
├── src/                       # Core orchestrator modules
│   ├── __init__.py
│   ├── orchestrator.py        # DAGOrchestrator and Task classes
│   ├── logger.py              # Logging utilities
│   └── main.py                # Entry point
├── tasks/                     # Pipeline task implementations
│   ├── __init__.py
│   ├── extract.py             # Data extraction tasks
│   ├── transform.py           # Data transformation tasks
│   ├── validate.py            # Data validation tasks
│   ├── load.py                # Data loading tasks
│   └── notify.py              # Notification tasks
├── data/                      # Data storage
│   ├── raw/                   # Raw input data
│   └── processed/             # Processed output data
├── logs/                      # Pipeline execution logs
├── tests/                     # Unit tests
│   ├── __init__.py
│   └── test_tasks.py          # Task unit tests
├── venv/                      # Virtual environment
└── README.md                  # This file
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Clone or download the repository:
```bash
cd pipeline-orchestrator
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install pyspark pandas pytest schedule
```

## Quick Start

Run the sales pipeline:
```bash
python -m src.main
```

This will execute the default DAG pipeline with the following tasks in order:
1. **Extract** - Pulls 500 sales records from the source
2. **Transform** - Cleans and enriches the data
3. **Validate** - Runs data quality checks
4. **Load** - Writes data to the warehouse
5. **Notify** - Sends a completion report

## Core Components

### DAGOrchestrator

The main orchestrator class that manages task execution, dependency resolution, and retry logic.

**Key Features:**
- Dependency-based task execution
- Automatic retry on failure
- Task context passing between tasks
- Execution summary reporting

**Example Usage:**
```python
from src.orchestrator import DAGOrchestrator, Task
from tasks.extract import extract_sales_data

dag = DAGOrchestrator("my_pipeline")

dag.add_task(Task(
    name="extract",
    func=extract_sales_data,
    args=[500],
    retries=2
))

result = dag.run()
```

### Task

A dataclass representing a single task in the pipeline.

**Parameters:**
- `name` (str): Unique task identifier
- `func` (Callable): The function to execute
- `args` (list): Arguments to pass to the function
- `retries` (int): Number of retry attempts (default: 2)
- `depends_on` (List[str]): List of task names this task depends on

### TaskRun

Tracks execution metadata for each task run (status, duration, error messages).

## Task Modules

### Extract Tasks (`tasks/extract.py`)
- `extract_sales_data(num_records)`: Extracts sales records to `data/raw/sales_raw.csv`

### Transform Tasks (`tasks/transform.py`)
- `transform_sales_data(raw_data_path)`: Cleans and enriches data, outputs to `data/processed/sales_transformed.csv`

### Validate Tasks (`tasks/validate.py`)
- `validate_output(data_path)`: Runs data quality checks and returns validation results

### Load Tasks (`tasks/load.py`)
- `load_to_warehouse(data_path)`: Simulates loading data to a data warehouse

### Notify Tasks (`tasks/notify.py`)
- `send_notification(validation_results, stats)`: Sends pipeline completion report and logs results

## Running Tests

Execute the test suite:
```bash
pytest tests/
```

## Configuration

### Retry Logic

Tasks support automatic retry on failure:
```python
Task(
    name="critical_task",
    func=my_function,
    retries=3  # Will retry up to 3 times before failing
)
```

### Task Dependencies

Tasks can depend on outputs from previous tasks:
```python
Task(
    name="transform",
    func=transform_sales_data,
    args=["__context__"],  # Injects result from dependency
    depends_on=["extract"],
    retries=2
)
```

