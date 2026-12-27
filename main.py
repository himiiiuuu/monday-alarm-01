"""Monday Ate My Alarm: one funny excuse line (<=160 characters)."""

import os

EXCUSE = (
    "Monday update: my alarm across the room worked "
    "— I got up at 7, turned it off, and got back in bed "
    "like that counted as exercise."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
