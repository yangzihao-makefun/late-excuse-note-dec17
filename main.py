import os

# Late-excuse entry: the punctual train.
# Commuters plan around delays so completely
# that an on-time train becomes the disruption.
# Believable, sendable to a boss, and the shock
# is doing all the comic work in one clause.
# Revision: ten minutes keeps it believable.
LINE = (
    "Running ten minutes behind \u2014 the train arrived on time "
    "for once and I was too shocked to board it."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
