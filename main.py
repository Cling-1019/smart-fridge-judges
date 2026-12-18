"""The smart fridge reports to the family group chat at 2 AM."""

import os

MESSAGE = (
    "Family group: fourth visit tonight, folks. The leftover "
    "chicken has filed a restraining order, and my light bill "
    "is now just rent for your indecision."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
