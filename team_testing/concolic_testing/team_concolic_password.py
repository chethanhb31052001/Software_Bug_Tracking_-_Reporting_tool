
import sys
from pathlib import Path

from z3 import String, Solver, Contains, Not, sat

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "src" / "bug_tracker"))

import main


def concrete_execution(stored_hash):
    """Execute the application's password-hash verification function."""
    has_separator = "$" in stored_hash
    result = main.verify_password("test-password", stored_hash)

    return has_separator, result


def generate_opposite_path(concrete_has_separator):
    """Use Z3 to generate an input for the opposite branch."""
    symbolic_hash = String("stored_hash")
    solver = Solver()

    if concrete_has_separator:
        solver.add(Not(Contains(symbolic_hash, "$")))
    else:
        solver.add(Contains(symbolic_hash, "$"))

    if solver.check() == sat:
        return solver.model().eval(
            symbolic_hash, model_completion=True
        ).as_string()

    return None


def run_concolic_test():
    concrete_input = "invalid_hash"

    print("CONCRETE EXECUTION")
    concrete_path, concrete_result = concrete_execution(concrete_input)

    print("Input:", repr(concrete_input))
    print("Separator present:", concrete_path)
    print("Application result:", concrete_result)

    print("\nSYMBOLIC PATH FLIPPING")
    generated_input = generate_opposite_path(concrete_path)

    if generated_input is None:
        print("Z3 could not generate an alternative input.")
        return

    print("Z3-generated alternative:", repr(generated_input))

    alternative_path, alternative_result = concrete_execution(
        generated_input
    )

    print("Alternative separator present:", alternative_path)
    print("Alternative application result:", alternative_result)

    if alternative_path != concrete_path:
        print("\nCONCOLIC PATH FLIP: SUCCESS")
    else:
        print("\nCONCOLIC PATH FLIP: NOT ACHIEVED")


if __name__ == "__main__":
    run_concolic_test()
