"""Write one funny line about a New Year's resolution already broken.

Candidates considered:
- doomscrolling in bed while researching whether it ruins sleep
- ordering delivery to the gym parking lot
- buying a planner to record being broke
- eating a gingerbread house and calling it renovation
The gingerbread line won for specificity, a visual twist, and a sharp ending.
"""

import os

LINE = "I swore off sugar, then demolished the entire gingerbread house and called it a home renovation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
