import os

LINE = (
    "The 7:12 lift stopped at every floor, the 7:26 between floors, "
    "and the 7:41 was me sprinting upstairs to a meeting on punctuality."
)


def main():
    assert 1 <= len(LINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
