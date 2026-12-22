import os

ENTRY = (
    "Fry one egg in 1 tablespoon chili crisp for 90 seconds, until its "
    "edges frizzle lacy-crisp and the yolk stays molten; spoon the "
    "garlicky oil over and break the yolk into it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
