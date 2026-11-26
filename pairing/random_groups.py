import random
from datetime import datetime
from pathlib import Path
from sys import argv

PAIRING_DIR = Path(__file__).resolve().parent
REPO_ROOT = PAIRING_DIR.parent
MEMBERS_FILE = PAIRING_DIR / "members.txt"
GROUPS_DIR = REPO_ROOT / "groups"


def chunks(items, chunk_size):
    """Yield successive chunk_size-sized chunks from items."""
    for index in range(0, len(items), chunk_size):
        yield items[index : index + chunk_size]


def resolve_group_size():
    return int(argv[1]) if len(argv) > 1 else 2


def read_member_list():
    MEMBERS_FILE.touch(exist_ok=True)
    with MEMBERS_FILE.open() as member_file:
        members = [name.strip() for name in member_file if name.strip()]

    if not members:
        raise ValueError("members.txt is empty. Please add one participant per line.")

    return members


def write_groups_file(pairings):
    date = datetime.now().strftime("%Y_%m_%d")
    GROUPS_DIR.mkdir(exist_ok=True)
    groups_file = GROUPS_DIR / f"{date}_groups.txt"

    with groups_file.open("w") as file_handle:
        file_handle.write(str(pairings))

    return groups_file


def main():
    size = resolve_group_size()
    if size < 1:
        raise ValueError("Group size must be at least 1.")

    attendees = read_member_list()
    random.shuffle(attendees)
    pairings = list(chunks(attendees, size))
    groups_file = write_groups_file(pairings)

    for group_number, group in enumerate(pairings, start=1):
        print(group_number, ":", group)

    print()
    print(f"Saved groups to {groups_file}")


if __name__ == "__main__":
    main()
