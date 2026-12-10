
# SafeContext
### Python Context Manager Toolkit

**Measure execution. Manage resources. Clean up safely.**

SafeContext is a Python project developed as an academic case study to demonstrate how context managers simplify resource management, measure execution time, handle exceptions, and perform automatic cleanup.

The project implements both class-based and generator-based context managers using Python's built-in libraries.

---

## 1. Project Objectives

- Understand how Python context managers work.
- Implement `__enter__()` and `__exit__()` methods.
- Measure code execution time.
- Create and manage temporary working directories.
- Restore the original working directory after execution.
- Handle exceptions safely.
- Understand `contextlib.contextmanager` and `contextlib.suppress`.
- Test typical, boundary, and invalid scenarios.

## 2. Features

### Timer Context Manager

A custom `Timer` class measures the execution time of a code block using `time.perf_counter()`.

It demonstrates:
- Starting and stopping a timer automatically.
- Calculating elapsed execution time.
- Detecting exceptions.
- Exception propagation when `__exit__()` returns `False`.
- Exception suppression when `__exit__()` returns `True`.

### Temporary Working Directory

A generator-based context manager creates a temporary directory using `tempfile.mkdtemp()`.

It:
- Stores the original working directory.
- Changes the current working directory.
- Supports temporary file creation and reading.
- Restores the original working directory.
- Deletes the temporary directory and its contents using `shutil.rmtree()`.

### Exception Handling

The project demonstrates:
- Exception propagation.
- Exception suppression.
- Cleanup during exceptions.
- `try-except` compared with `contextlib.suppress()`.

### Automated Unit Testing

Six automated tests verify the project's functionality:

**Timer Tests**
- Normal timer execution.
- Exception propagation.
- Exception suppression.

**Temporary Directory Tests**
- Typical case: normal file creation, reading, and cleanup.
- Boundary case: handling an empty file.
- Invalid case: cleanup when an exception occurs.

## 3. Technologies Used

- Python 3
- `time`
- `os`
- `tempfile`
- `shutil`
- `contextlib`
- `unittest`

No external Python packages are required.

## 4. Project Structure

```text
SafeContext/
│
├── main.py
├── README.md
├── ANALYSIS.md
│
├── ctxkit/
│   ├── __init__.py
│   ├── timer.py
│   └── temp_workdir.py
│
├── tests/
│   └── test_ctxkit.py
│
└── outputs/
    ├── main_output.txt
    └── test_results.txt
```

## 5. How to Run the Project

### Step 1: Open the project

Open the SafeContext folder in VS Code.

### Step 2: Run the main program

```bash
python3 main.py
```

### Step 3: Run automated tests

```bash
python3 -m unittest discover -s tests -v
```

### Step 4: Save the main program output

```bash
python3 main.py | tee outputs/main_output.txt
```

### Step 5: Save the test results

```bash
python3 -m unittest discover -s tests -v 2>&1 | tee outputs/test_results.txt
```

## 6. Test Results

All six automated unit tests have passed.

| Test Case | Description | Result |
|---|---|---|
| Timer Normal | Records start and end times | Passed |
| Timer Exception | Allows exception propagation | Passed |
| Timer Suppression | Suppresses an exception | Passed |
| Typical | Creates, reads, and cleans up a file | Passed |
| Boundary | Handles an empty file | Passed |
| Invalid | Cleans up after an exception | Passed |

**Overall Result: 6 out of 6 tests passed.**

## 7. Important Python Concepts

| Concept | Purpose |
|---|---|
| `with` statement | Manages entry and exit of a context |
| `__enter__()` | Executes when entering a context |
| `__exit__()` | Executes when leaving a context |
| `yield` | Temporarily gives control to the with block |
| `try-finally` | Ensures cleanup code runs |
| `contextmanager` | Creates a context manager from a generator |
| `suppress()` | Ignores specified exception types |
| `perf_counter()` | Measures elapsed execution time |
| `tempfile` | Creates temporary files and directories |
| `unittest` | Runs automated tests |

## 8. Analytical Questions

The project also includes `ANALYSIS.md`, which explains:

1. What happens when `__exit__()` returns `True`.
2. Why `try-finally` is necessary in a generator-based context manager.
3. The limitations of context managers and possible improvements.

## 9. Conclusion

SafeContext demonstrates how Python context managers simplify resource management and improve program reliability.

Through practical implementations and automated tests, the project explores execution timing, temporary directory management, exception handling, and automatic cleanup.

---

**Project:** SafeContext  
**Category:** Python Programming  
**Topic:** Context Managers and Resource Management  
**Purpose:** Academic Case Study

