LINE = (
    "Per your 'let's circle back,' we've circled 14 times since March "
    "— I'm no longer in a meeting, I'm in orbit, and nobody has "
    "scheduled a landing."
)


def main() -> None:
    assert len(LINE) <= 200
    print(LINE)


if __name__ == "__main__":
    main()
