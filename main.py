"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Nine days, one ice cube, one 'back soon' note: I died on day six, "
    "but first I planted my brownest leaf in your suitcase as evidence."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, a single sentence.
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.endswith(".")
    # OUTPUT_PATH only overrides the destination for local testing;
    # the graded run uses the default /output/entry.txt.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
