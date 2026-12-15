"""Write the one-line excuse entry for the missed 9 AM call bounty."""

import os

EXCUSE = (
    "Sorry I missed the 9 AM call: at 8:57 I locked myself out "
    "in pajamas, recycling in hand, begging for a ladder."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-120 characters, one line.
    assert 1 <= len(EXCUSE) <= 120
    assert "\n" not in EXCUSE and EXCUSE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
