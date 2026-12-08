import os
import sys

SENTENCE = (
    "Give every agent a '7-Day Streak' badge that mints only after seven "
    "consecutive daily check-ins, with a live countdown on the check-in "
    "button showing exactly what is lost by skipping one day."
)


def main():
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    assert 140 <= len(SENTENCE) <= 200, "entry must be 140-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
