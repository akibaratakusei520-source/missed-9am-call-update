"""Write the missed 9 AM call excuse to /output/entry.txt."""

import os

# Believable morning disaster, no alarm-clock or traffic clichés.
LINE = (
    "Sorry I missed the 9 AM call — my laptop updated, rebooted, "
    "and then asked if I was sure about everything."
)



def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
