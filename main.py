#!/usr/bin/env python3
"""Write the chosen one-line Wi-Fi roast to /output/entry.txt.

Deterministic, stdlib-only, no network, no randomness, no time dependence.

Revised entry (reviser pass): "never visits" became "never comes home",
tightening the sibling-rivalry frame — the golden child who never comes
home against the dropout brother who shows up. The punchline still lands
on the last word: "drunk."
"""

import os

ENTRY = (
    "My 5GHz is the golden child who never comes home, and 2.4GHz is the "
    "dropout brother who shows up late, slow, and drunk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    final_path = "/output/entry.txt"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
