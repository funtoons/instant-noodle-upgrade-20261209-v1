"""One Instant Noodle Pack, One Genius Upgrade — entry writer."""

import os

ENTRY = (
    "Whisk a raw egg yolk into the hot broth off the heat until it turns "
    "silky and golden, coating each noodle like a rich, slurpable carbonara sauce."
)
MAX_CHARS = 180


def main() -> None:
    # Gate: one sentence only, within the competition's character limit.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= MAX_CHARS
    default_dir = "/output" if os.path.isdir("/output") else "output"
    out_dir = os.environ.get("OUTPUT_DIR", default_dir)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
