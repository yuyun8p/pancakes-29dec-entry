"""One-line pancake recipe entry.

The whole entry is a single cookable line: ratio, leavening with the
acid in the buttermilk, a rest, pan heat, the bubble flip cue, and
brown butter as the memorable trick.
"""

import os

LINE = (
    "2c flour to 1 3/4c buttermilk, 1 egg, 2T sugar, 2t baking powder, "
    "1/2t soda, salt: whisk just lumpy, rest 10 min, medium buttered pan, "
    "flip when bubbles pop, edges set; trick: brown butter in batter."
)


def main():
    # Prefer the grader's /output directory; fall back to the cwd so the
    # script also works when run locally by hand.
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        target = "./entry.txt"
    try:
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
