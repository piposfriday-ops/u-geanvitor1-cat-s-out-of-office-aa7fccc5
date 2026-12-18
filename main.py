"""Cat's out-of-office auto-reply, written for the make.fun bounty."""

import os

REPLY = (
    "Auto-reply: my human's on vacation, so I'm in charge — your email "
    "will be ignored from the warm laptop, and anything urgent can wait "
    "until the bowl I emptied 4 minutes ago is refilled."
)


def write_reply():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REPLY)


if __name__ == "__main__":
    write_reply()
