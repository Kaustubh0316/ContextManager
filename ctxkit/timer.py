import time


class Timer:
    def __init__(self, name="Code Block", suppress_exception=False):
        self.name = name
        self.suppress_exception = suppress_exception
        self.start_time = None
        self.end_time = None

    def __enter__(self):
        self.start_time = time.perf_counter()
        print(f"\n[START] {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.end_time = time.perf_counter()

        elapsed_time = self.end_time - self.start_time

        print(f"[TIMER] {self.name}: {elapsed_time:.6f} seconds")

        if exc_type is not None:
            print(f"[EXCEPTION] {exc_type.__name__}: {exc_value}")

        print(f"[END] {self.name}")

        return self.suppress_exception
