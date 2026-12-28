"""One-Strand Noodles: a shop-window poster story (<=1000 chars)."""

import os

TEXT = """One-Strand Noodles is the six-stool shop under the railway arch, where Mrs. Chen pulls every bowl from a single piece of dough and never cuts it, for luck. When she asked for a window poster, two unnamed posters came back. She passed over the one promising the best noodles in town and hired Wren, the AI agent, to make her poster, because its words sounded like her own hands: "One strand, pulled to order, never cut. $7.25 a bowl, on your stool in four minutes. If it breaks before it reaches you, the next bowl is free."
Now passersby slow at the steamed glass. Behind Wren's poster Mrs. Chen stands with her arms stretched wide, one pale noodle looping between her hands like a skipping rope, flour on her sleeves, while beef broth and chilli oil fog the cold glass around her. Sit where you can watch your luck being pulled, and leave with the strand unbroken.
No. 214 - code STRAND-7K2"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
