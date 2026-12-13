import unittest
import runpy
import io

from pathlib import Path
from contextlib import redirect_stdout


IMPLEMENTATION = Path(__file__).parent / "implementation"


class AdditionalSprint3Tests(unittest.TestCase):

    def test_UR36_main_execution(self):
        with redirect_stdout(io.StringIO()) as output:
            runpy.run_path(
                str(IMPLEMENTATION / "UR36_Implementation.py"),
                run_name="__main__"
            )

        self.assertIn("Authentication Testing", output.getvalue())

    def test_UR38_main_execution(self):
        with redirect_stdout(io.StringIO()) as output:
            runpy.run_path(
                str(IMPLEMENTATION / "UR38_Implementation.py"),
                run_name="__main__"
            )

        self.assertIn("Input Validation Testing", output.getvalue())

    def test_UR39_main_execution(self):
        with redirect_stdout(io.StringIO()) as output:
            runpy.run_path(
                str(IMPLEMENTATION / "UR39_Implementation.py"),
                run_name="__main__"
            )

        self.assertIn("Project A bugs", output.getvalue())


if __name__ == "__main__":
    unittest.main()