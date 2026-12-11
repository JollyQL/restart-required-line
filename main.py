"""Write the honest restart-required popup line to /output/entry.txt.

The joke: 'Remind me later' was never a choice, only a countdown
that ends at the worst possible moment.
"""

import os

LINE = (
    "Restart required to install updates. We gave you 'Remind me later' "
    "for weeks; today, with 40 tabs unsaved, later has arrived."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
