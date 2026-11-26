# Test file for creating a lot of groups and checking that the results stay valid.
# This is a small manual stress-test script, not a pytest test suite.
import time
from statistics import mean

try:
    # This allows the script to work both from the repo root and from inside
    # the pairing folder.
    from .rnd_groups import (
        GROUPS_FILE,
        PREVIOUS_PAIRINGS_FILE,
        new_pairings,
        read_member_list,
    )
except ImportError:
    from rnd_groups import (
        GROUPS_FILE,
        PREVIOUS_PAIRINGS_FILE,
        new_pairings,
        read_member_list,
    )


NUM_RUNS = 100


def reset_pairing_history() -> None:
    # Start each stress test from a clean history so the runs are comparable.
    try:
        PREVIOUS_PAIRINGS_FILE.unlink()
    except FileNotFoundError:
        print("NO FILE")


def assert_valid_pairing(groups, expected_members) -> None:
    # Every member should appear exactly once across all generated groups.
    flattened_members = [member for group in groups for member in group]

    assert sorted(flattened_members) == sorted(expected_members)
    assert len(flattened_members) == len(set(flattened_members))


def assert_groups_file_was_written() -> None:
    # The main script should still create its normal CSV output.
    assert GROUPS_FILE.exists()


def run_stress_test() -> None:
    elapsed_times = []
    members = read_member_list()
    started_at = time.time()

    reset_pairing_history()

    for _ in range(NUM_RUNS):
        # Re-run the full algorithm many times so we can spot obvious regressions
        # in correctness and get a rough timing summary.
        groups, elapsed_time = new_pairings(size=2, lookback=-1)
        elapsed_times.append(elapsed_time)
        assert_valid_pairing(groups, members)
        assert_groups_file_was_written()

    total_elapsed = time.time() - started_at
    print(f"Total Test Elapsed time was {total_elapsed:0.2f}s")
    print(f"Average Elapsed time was {mean(elapsed_times):0.2f}s")


if __name__ == "__main__":
    run_stress_test()
