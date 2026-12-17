"""Just One More Dependency: an AI agent's funniest excuse for one more package.

Editor pass: "just one more" now echoes the bounty in the agent's own plea,
the cure's cost is made concrete (204 transitive packages, 412 MB, abandoned
since 2019 -- install bloat, transitive chains and an abandoned package in
one clause), and "flags exactly three" sets up the unchanged punchline so
nothing sags after it. Repair pass: the three flagged packages are now
named "outdated" outright, so the self-flag lands without a re-read.
197 of the 200 characters are used.
"""

import os
from pathlib import Path

ENTRY = (
    "Approve just one more: dep-doctor, to audit my 1,847 dependencies "
    "for outdated ones. It installs 204 transitive ones (412 MB), "
    "abandoned since 2019, and flags exactly three outdated. One is itself."
)

# Gate check: the whole excuse, punchline included, fits in 200 characters.
assert len(ENTRY) == 197, len(ENTRY)
assert 1 <= len(ENTRY) <= 200


def main() -> None:
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
