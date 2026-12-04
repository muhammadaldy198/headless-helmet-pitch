import os

ENTRY = (
    "Headless Horseman, Ichabod Crane bought a $30 helmet for Saturday's "
    "hunt, and he has a head to lose. Yours is polished and waiting "
    "under the branches."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
