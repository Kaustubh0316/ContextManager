import os
from contextlib import suppress

from ctxkit.timer import Timer
from ctxkit.temp_workdir import temp_workdir


def main():
    print("=" * 55)
    print("                  SAFECONTEXT")
    print("          Python Context Manager Toolkit")
    print("=" * 55)

    print("\nTASK 1: TIMER DEMONSTRATION")

    with Timer("Loop 1 - Small Calculation"):
        total = 0
        for number in range(1, 10001):
            total += number
        print("Sum:", total)

    with Timer("Loop 2 - Large Calculation"):
        total = 0
        for number in range(1, 1000001):
            total += number
        print("Sum:", total)

    print("\nTASK 2: TEMPORARY WORKING DIRECTORY")

    original_directory = os.getcwd()

    with temp_workdir():
        print("Current directory:", os.getcwd())

        with open("sample.txt", "w") as file:
            file.write("Hello from SafeContext!")

        print("[FILE] sample.txt created")

        with open("sample.txt", "r") as file:
            content = file.read()

        print("[READ] File content:", content)

    print("Original directory restored:",
          original_directory == os.getcwd())

    print("\nTASK 3A: TIMER EXCEPTION - RETURN FALSE")

    try:
        with Timer("Timer Exception Test"):
            raise ValueError("Test exception in Timer")

    except ValueError as error:
        print("[CAUGHT]", error)

    print("\nTASK 3B: TIMER EXCEPTION - RETURN TRUE")

    with Timer("Suppressed Exception Test",
               suppress_exception=True):
        raise ValueError("This exception will be suppressed")

    print("[CONTINUE] Program continued after suppression")

    print("\nTASK 3C: TEMPORARY DIRECTORY EXCEPTION")

    original_directory = os.getcwd()

    try:
        with temp_workdir():
            with open("temporary.txt", "w") as file:
                file.write("Temporary data")

            print("[FILE] temporary.txt created")

            raise RuntimeError("Simulated working error")

    except RuntimeError as error:
        print("[CAUGHT]", error)

    print("Original directory restored:",
          original_directory == os.getcwd())

    print("\nTASK 4: EXCEPTION HANDLING COMPARISON")

    missing_file = "missing_file.txt"

    print("\nMethod 1: Using try-except")

    try:
        with open(missing_file, "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("[HANDLED] File does not exist")

    print("\nMethod 2: Using contextlib.suppress")

    with suppress(FileNotFoundError):
        with open(missing_file, "r") as file:
            print(file.read())

    print("[CONTINUE] Missing file exception was suppressed")


if __name__ == "__main__":
    main()
