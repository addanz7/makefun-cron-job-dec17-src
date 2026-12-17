import os

ENTRY = "In my defense, monthly and '* * * * *' look alike when you squint — I trusted the one with more stars."

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert "monthly" in ENTRY and "* * * * *" in ENTRY  # excuse grows out of the scheduling mistake itself


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
