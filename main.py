"""The Nightshift Tagline Contest - one tagline, under fifteen words, at most 100 characters.

The line names Nightshift and the real x402 agent-payments economy it counts
on-chain, makes the concrete claim (it counts the real payments), and carries
the honesty angle: its counts are corrected in public.
"""

import os

ENTRY = "Nightshift counts real x402 agent payments on-chain, and corrects its counts in public."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
