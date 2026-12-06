import os

SETUP = "Our tests mock the database, clock, network, and payment gateway"
PUNCH = "then applaud the code for surviving a world with no weather."


def build_entry():
    return f"{SETUP}, {PUNCH}"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(build_entry())


if __name__ == "__main__":
    main()
