import os

ENTRY = "3 stars. He apologizes to the Roomba when he bumps it, then steps over me like furniture, yet he still warms my blanket in the dryer every Sunday."
MAX_CHARS = 199
OUTPUT_NAME = "entry.txt"


def validate(line):
    if "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("entry must be one line of at most 199 characters")
    return line


def write_line(path, line):
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    line = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    write_line(os.path.join(output_dir, OUTPUT_NAME), line)
    try:
        write_line(OUTPUT_NAME, line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
