"""The Cold-Email Subject Line Formula: name, result, peer, timeframe.

Formula plus filled example stays under 40 words, and the example follows
the formula slot for slot so a team can refill it for any recipient.
"""

LINE = (
    "[Name]: [result] for [peer] in [timeframe] — worth a look? "
    "Example: Maya: 31% fewer no-shows for Bright Dental in 6 weeks "
    "— worth a look?"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
