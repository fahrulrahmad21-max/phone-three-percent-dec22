"""Write what a phone at 3% battery says (at most 140 characters)."""

WARNING = "I'm at 3%, so choose wisely"
CHOICES = "your flashlight, your maps"
PUNCHLINE = "one last look at the photo of the charger you left at home"

LINE = f"{WARNING}: {CHOICES}, or {PUNCHLINE}."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
