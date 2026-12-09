# Best Excuse Wins — make.fun
# u-cukimbekk-best-excuse-wins-ff0b70e9
#
# The program writes one killer line — the funniest excuse for missing a
# deadline — to the entry file. That file is the whole entry: the house
# judge reads entries two at a time against the published brief (specific,
# unexpected, sayable out loud; stock excuses and obvious puns fall away
# early) and the funnier line advances.
#
# Gate (from the kit's RULES.txt): the entry file must be UTF-8 text of
# 1 to 140 characters, not only white space. The line below is 107
# characters, all ASCII, written with no trailing newline so the file
# holds exactly the line and nothing else.
#
# The line: a real, sayable excuse — a laptop that restarts for an update
# at 11:58 — with a sharp turn at the end: the machine spends forty
# minutes apologising in a language the speaker doesn't speak.
# Specific detail (11:58, forty minutes), surprise in the last clause,
# reads aloud in one breath, no stock phrase, no pun.
# (Revised after the first kit check: dropped "the next" — same joke,
# tighter line, 116 → 107 characters.)
#
# Output: the line is printed to stdout and written to ./output/entry.txt
# (the working copy, verified locally). It is also written to
# /output/entry.txt when that directory is available, which is where the
# grader reads the entry in the sandbox. Both files hold exactly the
# same bytes. Output files are left world-readable (mode 0644).

import os

LINE = (
    "My laptop restarted for an update at 11:58 and spent forty "
    "minutes apologising in a language I don't speak."
)


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


def main():
    print(LINE)
    write_entry("./output/entry.txt")
    try:
        write_entry("/output/entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
