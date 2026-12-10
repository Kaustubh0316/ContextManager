import os
import unittest

from ctxkit.timer import Timer
from ctxkit.temp_workdir import temp_workdir


class SafeContextTests(unittest.TestCase):

    # TIMER TESTS

    def test_timer_normal_execution(self):
        """Test that Timer records start and end times."""

        with Timer("Normal Timer Test") as timer:
            result = 10 + 20

        self.assertEqual(result, 30)
        self.assertIsNotNone(timer.start_time)
        self.assertIsNotNone(timer.end_time)
        self.assertGreaterEqual(timer.end_time, timer.start_time)

    def test_timer_exception_propagation(self):
        """Test that Timer allows exceptions when returning False."""

        with self.assertRaises(ValueError):
            with Timer("Exception Propagation Test"):
                raise ValueError("Test exception")

    def test_timer_exception_suppression(self):
        """Test that Timer suppresses exceptions when returning True."""

        with Timer("Exception Suppression Test",
                   suppress_exception=True):
            raise ValueError("Suppressed exception")

        self.assertTrue(True)

    # TEMPORARY DIRECTORY TESTS

    def test_typical_case(self):
        """Test normal file creation and cleanup."""

        original_directory = os.getcwd()
        temporary_path = None

        with temp_workdir() as temporary_path:
            with open("sample.txt", "w") as file:
                file.write("SafeContext test")

            with open("sample.txt", "r") as file:
                content = file.read()

            self.assertEqual(content, "SafeContext test")
            self.assertTrue(os.path.exists("sample.txt"))

        self.assertEqual(os.getcwd(), original_directory)
        self.assertFalse(os.path.exists(temporary_path))

    def test_boundary_case(self):
        """Test handling of an empty file."""

        temporary_path = None

        with temp_workdir() as temporary_path:
            with open("empty.txt", "w") as file:
                pass

            with open("empty.txt", "r") as file:
                content = file.read()

            self.assertEqual(content, "")
            self.assertTrue(os.path.exists("empty.txt"))

        self.assertFalse(os.path.exists(temporary_path))

    def test_invalid_case(self):
        """Test cleanup when an exception occurs."""

        original_directory = os.getcwd()
        temporary_path = None

        with self.assertRaises(RuntimeError):
            with temp_workdir() as temporary_path:
                with open("error.txt", "w") as file:
                    file.write("Temporary information")

                raise RuntimeError("Intentional test exception")

        self.assertEqual(os.getcwd(), original_directory)
        self.assertFalse(os.path.exists(temporary_path))


if __name__ == "__main__":
    unittest.main(verbosity=2)
