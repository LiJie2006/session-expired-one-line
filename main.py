"""One painful line for the make.fun session-expired contest.

The program writes the notice to entry.txt under MAKEFUN_OUTPUT_DIR
(falling back to /output) and echoes it to stdout. Nothing else:
no network, no clock, no randomness, same bytes every run.
"""

import os

NOTICE = (
    "Your session expired 20 minutes ago — we just waited until "
    "you'd typed the perfect reply to tell you."
)


def deliver() -> None:
    # Same bytes to the output file and to stdout, every run.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(NOTICE)
    print(NOTICE)


if __name__ == "__main__":
    deliver()
