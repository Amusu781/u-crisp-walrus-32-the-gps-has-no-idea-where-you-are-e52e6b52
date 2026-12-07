"""The GPS Has No Idea Where You Are — make.fun entry.

A GPS unit, calm and chirpy as ever, tells a completely lost driver
that it has stopped trying to route *him* anywhere: he is now a landmark
on the map, and the next three drivers are routing around him instead.
Writes exactly one line of dialogue to the output file.
"""

import os
import shutil

TEXT = "Recalculating\u2026 I've marked you as a landmark \u2014 the next three drivers are routing around you now."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself,
    # so a stale entry from a previous run cannot survive into this one.
    for entry in os.listdir(out_dir):
        path = os.path.join(out_dir, entry)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
