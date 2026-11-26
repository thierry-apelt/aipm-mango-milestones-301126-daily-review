# most of the code was stolen from here - https://github.com/neuefische/muc-ds-22-3-daily-review/tree/main/pairing
# Andreas, Aljoscha and Evgeny are honest thieves :), thanks Louis!
import csv
import os
import pickle
import random
import sys
import time
from itertools import combinations
from math import factorial, floor
from pathlib import Path

Member = str | int
Group = tuple[Member, ...]
Pairing = list[Group]
PairingRecord = tuple[Group, ...]
Score = tuple[int, int, int]
CoOccurrenceTable = dict[Member, dict[Member, int]]


# Keep all pairing files next to this script so the command works from any folder.
PAIRING_DIR = Path(__file__).resolve().parent
MEMBERS_FILE = PAIRING_DIR / "members.txt"
PREVIOUS_PAIRINGS_FILE = PAIRING_DIR / "prev_pairings.pickle"
GROUPS_FILE = PAIRING_DIR / "groups.csv"
CO_OCCURRENCE_FILE = PAIRING_DIR / "co_occurrence.csv"
DEFAULT_LOOKBACK = -1


# calculate the k-th permutations of a list S
def kth_permutation(members: list[Member], permutation_index: int) -> Group:
    # Convert one permutation number into one concrete ordering of members.
    remaining_members = list(members)
    ordered_members: list[Member] = []

    while remaining_members:
        step_size = factorial(len(remaining_members) - 1)
        member_index = int(floor(permutation_index / step_size))
        chosen_member = remaining_members[member_index]
        permutation_index %= step_size
        ordered_members.append(chosen_member)
        remaining_members = (
            remaining_members[:member_index] + remaining_members[member_index + 1 :]
        )

    return tuple(ordered_members)


# read the member textfile containing one name per row
def read_member_list() -> list[Member]:
    MEMBERS_FILE.touch(exist_ok=True)
    try:
        with MEMBERS_FILE.open() as member_file:
            lines = member_file.readlines()
        members: list[Member] = [name.strip("\n") for name in lines]
        # print(members)
    except OSError:
        print("CANNOT READ MEMBER LIST")
        members = []

    if len(members) == 0:
        members = list(range(1, 5))

    return members


# read the file where the previous groups are stored
# i made it a pickle, in future i would make it a csv
def read_previous_pairings() -> list[PairingRecord]:
    PREVIOUS_PAIRINGS_FILE.touch(exist_ok=True)
    try:
        with PREVIOUS_PAIRINGS_FILE.open("rb") as history_file:
            pairing_history = pickle.load(history_file)
    except (OSError, EOFError, pickle.PickleError):
        "CANNOT READ PREVIOUS GROUPS."
        pairing_history = []

    return pairing_history


def normalize_groups(groups: PairingRecord | Pairing) -> Pairing:
    return [tuple(sorted(group)) for group in groups]


def split_group_sizes(member_count: int, size: int) -> list[int]:
    # Match the old array_split behavior: earlier groups receive any leftovers.
    number_of_groups = member_count // size
    base_group_size = member_count // number_of_groups
    groups_with_one_extra_member = member_count % number_of_groups

    return [
        base_group_size + (1 if group_number < groups_with_one_extra_member else 0)
        for group_number in range(number_of_groups)
    ]


def split_members_into_groups(
    ordered_members: Group, target_group_sizes: list[int]
) -> Pairing:
    groups: Pairing = []
    start_index = 0

    for target_group_size in target_group_sizes:
        groups.append(
            tuple(ordered_members[start_index : start_index + target_group_size])
        )
        start_index += target_group_size

    return groups


def write_groups_csv(groups: Pairing) -> None:
    with GROUPS_FILE.open("w", newline="") as csv_file:
        writer = csv.writer(csv_file)

        for group_number, group in enumerate(groups, start=1):
            writer.writerow([group_number, *group])


def build_co_occurrence_table(
    pairing_history: list[PairingRecord], current_members: list[Member]
) -> tuple[list[Member], CoOccurrenceTable]:
    # Start with the current member order, then add historical names so the matrix
    # still includes people who only appear in older pairings.
    ordered_members = list(dict.fromkeys(current_members))

    for pairing in pairing_history:
        for group in pairing:
            for member in group:
                if member not in ordered_members:
                    ordered_members.append(member)

    co_occurrence_table = {
        member: {other_member: 0 for other_member in ordered_members}
        for member in ordered_members
    }

    for pairing in pairing_history:
        for group in pairing:
            normalized_group = tuple(sorted(group))
            for left_member, right_member in combinations(normalized_group, 2):
                co_occurrence_table[left_member][right_member] += 1
                co_occurrence_table[right_member][left_member] += 1

    return ordered_members, co_occurrence_table


def write_co_occurrence_csv(
    pairing_history: list[PairingRecord], current_members: list[Member]
) -> None:
    ordered_members, co_occurrence_table = build_co_occurrence_table(
        pairing_history, current_members
    )

    with CO_OCCURRENCE_FILE.open("w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([""] + ordered_members)

        for member in ordered_members:
            row = [member] + [
                co_occurrence_table[member][other_member]
                for other_member in ordered_members
            ]
            writer.writerow(row)


def build_recent_history_stats(
    pairing_history: list[PairingRecord], lookback: int
) -> tuple[
    dict[Group, int], dict[tuple[Member, Member], int], dict[tuple[Member, Member], int]
]:
    if not pairing_history or lookback <= 0:
        return {}, {}, {}

    # We track exact groups, repeated member pairs, and pair recency separately.
    # The search uses that same order when deciding which candidate is better.
    recent_pairings = pairing_history[-min(len(pairing_history), lookback) :]
    exact_group_counts: dict[Group, int] = {}
    pair_counts: dict[tuple[Member, Member], int] = {}
    pair_recency_scores: dict[tuple[Member, Member], int] = {}

    for recency_step, pairing in enumerate(recent_pairings, start=1):
        for group in pairing:
            normalized_group = tuple(sorted(group))
            exact_group_counts[normalized_group] = (
                exact_group_counts.get(normalized_group, 0) + 1
            )

            for member_pair in combinations(normalized_group, 2):
                pair_counts[member_pair] = pair_counts.get(member_pair, 0) + 1
                pair_recency_scores[member_pair] = (
                    pair_recency_scores.get(member_pair, 0) + recency_step
                )

    return exact_group_counts, pair_counts, pair_recency_scores


def score_pairing(
    candidate_pairing: Pairing,
    exact_group_counts: dict[Group, int],
    pair_counts: dict[tuple[Member, Member], int],
    pair_recency_scores: dict[tuple[Member, Member], int],
) -> Score:
    exact_group_repeats = 0
    repeated_pair_penalty = 0
    recent_pair_penalty = 0

    for group in candidate_pairing:
        normalized_group = tuple(sorted(group))
        exact_group_repeats += exact_group_counts.get(normalized_group, 0)

        for member_pair in combinations(normalized_group, 2):
            repeated_pair_penalty += pair_counts.get(member_pair, 0)
            recent_pair_penalty += pair_recency_scores.get(member_pair, 0)

    return exact_group_repeats, repeated_pair_penalty, recent_pair_penalty


def build_greedy_candidate(
    members: list[Member],
    target_group_sizes: list[int],
    pair_counts: dict[tuple[Member, Member], int],
    pair_recency_scores: dict[tuple[Member, Member], int],
    random_generator: random.Random,
) -> Pairing:
    # Build a good first draft by repeatedly picking the least-conflicting next
    # member for the current group.
    remaining_members = members[:]
    random_generator.shuffle(remaining_members)
    candidate_pairing: Pairing = []

    for target_group_size in target_group_sizes:
        current_group = [remaining_members.pop()]

        while len(current_group) < target_group_size:
            best_member = None
            best_member_score: tuple[int, int] | None = None
            candidate_members = remaining_members[:]
            random_generator.shuffle(candidate_members)

            for member in candidate_members:
                trial_group = tuple(sorted(current_group + [member]))
                trial_score = (
                    sum(
                        pair_counts.get(member_pair, 0)
                        for member_pair in combinations(trial_group, 2)
                    ),
                    sum(
                        pair_recency_scores.get(member_pair, 0)
                        for member_pair in combinations(trial_group, 2)
                    ),
                )

                if best_member_score is None or trial_score < best_member_score:
                    best_member = member
                    best_member_score = trial_score

            if best_member is None:
                raise RuntimeError("Could not build a candidate pairing.")

            current_group.append(best_member)
            remaining_members.remove(best_member)

        candidate_pairing.append(tuple(current_group))

    return normalize_groups(candidate_pairing)


def swap_group_members(
    groups: Pairing,
    left_group_index: int,
    left_member_index: int,
    right_group_index: int,
    right_member_index: int,
) -> Pairing:
    swapped_groups = [list(group) for group in groups]
    (
        swapped_groups[left_group_index][left_member_index],
        swapped_groups[right_group_index][right_member_index],
    ) = (
        swapped_groups[right_group_index][right_member_index],
        swapped_groups[left_group_index][left_member_index],
    )
    return normalize_groups(tuple(tuple(group) for group in swapped_groups))


def improve_pairing_with_swaps(
    candidate_pairing: Pairing,
    exact_group_counts: dict[Group, int],
    pair_counts: dict[tuple[Member, Member], int],
    pair_recency_scores: dict[tuple[Member, Member], int],
) -> tuple[Pairing, Score]:
    best_pairing = candidate_pairing
    best_score = score_pairing(
        best_pairing, exact_group_counts, pair_counts, pair_recency_scores
    )
    found_better_swap = True

    # Keep swapping members while each swap improves the score.
    while found_better_swap:
        found_better_swap = False

        for left_group_index in range(len(best_pairing)):
            for right_group_index in range(left_group_index + 1, len(best_pairing)):
                for left_member_index in range(len(best_pairing[left_group_index])):
                    for right_member_index in range(
                        len(best_pairing[right_group_index])
                    ):
                        swapped_pairing = swap_group_members(
                            best_pairing,
                            left_group_index,
                            left_member_index,
                            right_group_index,
                            right_member_index,
                        )
                        swapped_score = score_pairing(
                            swapped_pairing,
                            exact_group_counts,
                            pair_counts,
                            pair_recency_scores,
                        )

                        if swapped_score < best_score:
                            best_pairing = swapped_pairing
                            best_score = swapped_score
                            found_better_swap = True
                            break

                    if found_better_swap:
                        break
                if found_better_swap:
                    break
            if found_better_swap:
                break

    return best_pairing, best_score


# create the new pairings from the members with a group size of 'size'
# lookback defines how many previous pairings you compare with the new generated. if lookback > n-1 it will set to n-1
# the smaller the lookback the faster the algorithm but the greater
# default is lookback = -1 which will set it also to n-1
def new_pairings(size, lookback=-1):
    start_time = time.time()
    size = int(size)

    # read the member from .txt-file
    members = read_member_list()
    # read the previous pairings from .pickle-file
    pairing_history = read_previous_pairings()

    # How many groups are there?
    member_count = len(members)  # number of member
    if size < 1:
        raise ValueError("Group size must be at least 1.")
    if size > member_count:
        raise ValueError(
            f"Group size ({size}) cannot be larger than the number of members ({member_count})."
        )

    if lookback > member_count - 1:
        lookback = member_count - 1
        print(
            f"lookback to big: setting it to number of members -1 = {member_count - 1}"
        )
    elif lookback == -1:
        lookback = member_count - 1

    permutation_count = factorial(member_count)
    random_generator = random.Random()
    target_group_sizes = split_group_sizes(member_count, size)
    exact_group_counts, pair_counts, pair_recency_scores = build_recent_history_stats(
        pairing_history, lookback
    )

    # Try several candidates, improve each one, and keep the best score we see.
    max_attempts = min(max(2000, member_count * 500), permutation_count)
    best_pairing: Pairing | None = None
    best_score: Score | None = None

    print()

    for _ in range(max_attempts):
        # With history, build a smart starting point. Without history, start from
        # a random permutation because there is nothing to optimize against yet.
        if pairing_history:
            candidate_pairing = build_greedy_candidate(
                members,
                target_group_sizes,
                pair_counts,
                pair_recency_scores,
                random_generator,
            )
        else:
            permutation_index = random_generator.randint(0, permutation_count - 1)
            ordered_members = kth_permutation(members, permutation_index)
            candidate_pairing = split_members_into_groups(
                ordered_members, target_group_sizes
            )
            candidate_pairing = normalize_groups(candidate_pairing)

        # After the first draft, try local member swaps to improve the score.
        candidate_pairing, candidate_score = improve_pairing_with_swaps(
            candidate_pairing,
            exact_group_counts,
            pair_counts,
            pair_recency_scores,
        )

        if best_score is None or candidate_score < best_score:
            best_score = candidate_score
            best_pairing = candidate_pairing

        if candidate_score[0] == 0:
            break

    if best_pairing is None or best_score is None:
        raise RuntimeError("Could not generate pairings.")

    # If this triggers, we did not find a perfect "no exact repeated groups"
    # result within the attempt limit, so we use the best candidate we saw.
    if best_score[0] > 0:
        print(
            "Could not find fully unique groups after "
            f"{max_attempts} attempts; using best result with "
            f"{best_score[0]} repeated group(s)."
        )

    for group_number, group in enumerate(best_pairing, start=1):
        printable_group = str(group)[1:-1].replace("'", "")
        print(f"{group_number}: {printable_group}")

    # create csv with groups
    write_groups_csv(best_pairing)

    # add new pairs to previous pairings
    pairing_history.append(tuple(best_pairing))

    # save all previous pairings in pickle file
    try:
        with PREVIOUS_PAIRINGS_FILE.open("wb") as history_file:
            pickle.dump(pairing_history, history_file, protocol=pickle.HIGHEST_PROTOCOL)
            write_co_occurrence_csv(pairing_history, members)
    except OSError:
        print("COULD NOT WRITE THE PICKLE FILE :(")

    elapsed_time = time.time() - start_time
    print()
    print(f"Elapsed time was {elapsed_time:0.2f}s")

    return best_pairing, elapsed_time


def resolve_group_size():
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.environ.get("GROUP_SIZE"):
        return os.environ["GROUP_SIZE"]
    if os.environ.get("LOG_LEVEL"):
        return os.environ["LOG_LEVEL"]
    return "2"


def main():
    # lookback: how many previous generations should be compared with the new one
    new_pairings(size=resolve_group_size(), lookback=DEFAULT_LOOKBACK)


if __name__ == "__main__":
    main()
