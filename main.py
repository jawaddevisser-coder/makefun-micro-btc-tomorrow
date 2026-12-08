"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single sharp BTC price call for tomorrow (9 Dec 2026) to
/output/entry.txt: one committed direction with an exact target, the
key catalyst, and an exact invalidation level.

Output contract:
- Exactly one line of UTF-8 text, terminated by a single newline.
- The line commits to one direction, one exact price target, one
  catalyst, and one exact invalidation level — no hedging, no ranges.
- The write target is the first writable candidate from
  resolve_output_path(); the program exits 0 only after a successful
  write, and raises the last OSError if no candidate is writable.
"""

import os

CALL = (
    "Tomorrow BTC rallies to $49,300 as traders front-run the Fed's rate "
    "decision and dip-buyers keep pressing after the $40,864 washout; "
    "the call is dead if BTC closes below $45,800."
)


def resolve_output_path():
    """Return the ordered list of candidate output paths.

    Priority: the grader's MAKEFUN_OUTPUT_DIR, then the fixed
    /output/entry.txt, then a fallback beside this script.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    return candidates


def prepare_text(call):
    """Normalize the call to one non-empty line ending in a single newline."""
    text = call.strip().replace("\r\n", "\n").replace("\r", "\n")
    if not text:
        raise ValueError("price call must not be empty")
    return text + "\n"


def main():
    text = prepare_text(CALL)
    candidates = resolve_output_path()
    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
