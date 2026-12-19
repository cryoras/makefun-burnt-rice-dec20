import os

# Cold wet towel halts the scorch; lifting the lid away vents burnt steam.
# Slab-lifting with a shallow spoon and a finger-thick buffer keeps char out.
# A short uncovered rest clears smell before a gentle fluff restores texture.
TEXT = (
    "1. Off the heat onto a cold wet towel; lift the lid away from you and do not stir. "
    "2. Lift the top rice in slabs with a shallow spoon into a bowl, leaving a "
    "finger-thick buffer over the scorch. Never scrape. "
    "3. Rest uncovered 2 minutes to vent burnt steam, fluff gently, serve."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
