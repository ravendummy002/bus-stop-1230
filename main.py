#!/usr/bin/env python3
"""Print the bus's one-sentence excuse for sailing past your stop."""

EXCUSE_PARTS = [
    "Sorry, I saw you waving with that leaking grocery bag",
    "and panicked because my kneeling ramp has been making",
    "that grinding noise since Tuesday",
]

def build_excuse() -> str:
    ending = (
        "and I did not want to be the bus that finally flattened "
        "a carton of eggs in front of a whole queue."
    )
    return " ".join(EXCUSE_PARTS + [ending])


def main() -> None:
    print(build_excuse())


if __name__ == "__main__":
    main()
