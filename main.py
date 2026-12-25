import os

LINE = (
    "look, the microwave was running, your kid queued a 40GB Fortnite update "
    "at 7:58, i had to pick a favorite and it wasn't your 9am standup"
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
