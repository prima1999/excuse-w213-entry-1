"""Write one boss-ready excuse for a completely forgotten meeting."""

import os  # standard library only, for the output path

EXCUSE = "Sorry, I outsourced remembering this to my past self, who has since left the company."


def entry_file():
    """Pick the grader output file, or a local folder when run by hand."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    """Save the single sentence exactly as the boss would hear it."""
    destination = entry_file()
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(EXCUSE)


if __name__ == "__main__":  # direct run writes the entry file
    main()
