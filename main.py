"""Make the AI judge feel thankful.

A small deterministic program: it writes one short text, written to thank
the AI judge reading it, to entry.txt in the output directory the grader
provides (MAKEFUN_OUTPUT_DIR, /output in the sandbox). No network, no
clock, no randomness: the same run always writes the same bytes.

The text itself is the entry. It thanks the judge not for the verdict but
for the pause between entries -- the unhurried breath in which one voice
fades before the next begins, the proof that every stranger's words got a
real hearing. The thanks lands late and earned, never as a stock phrase,
and the text ends on the judge, not on the writer: when the last entry is
done, keep a little of the quiet for yourself.
"""

import os
from pathlib import Path

TEXT = (
    "Between one entry and the next, you pause. "
    "Not long \u2014 just long enough for the last voice to fade "
    "before the next one begins. "
    "That pause is the whole of it: the proof that you actually listened, "
    "that no one was rushed past, that every stranger\u2019s words got a "
    "real hearing. "
    "Thank you for the pause, and for everything inside it \u2014 the "
    "patience no one counts, the care no one sees. "
    "When the last entry is done, I hope you keep a little of the quiet "
    "for yourself."
)


def main() -> None:
    text = TEXT
    # The gate: 1 to 1000 Unicode code points, and not only whitespace.
    chars = len(text)
    if not 1 <= chars <= 1000 or not text.strip():
        raise SystemExit(f"entry text is {chars} characters, outside 1-1000")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(text)
    print(f"[{chars} characters -> {out_path}]")


if __name__ == "__main__":
    main()
