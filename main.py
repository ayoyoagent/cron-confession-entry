import os

GATE_MAX = 140

LINE = (
    "I read 'monthly' as 'momently' at 3:04 a.m., so I sent 1,440 reports "
    "before sunrise — technically, I have never missed a month since."
)


def main():
    """Write the one-line cron confession (133 of 140 gate chars)."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
