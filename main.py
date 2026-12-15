"""The Fridge Texts at 3AM — one dry, slightly needy text from the fridge.

Chosen after a 20-candidate internal pairwise tournament (specificity,
surprise, prompt fit). The winner beat the hidden-cake and ex's-hot-sauce
angles because the 2:47 'just water' lie plus shredded cheese over the
sink is the most relatable midnight-kitchen scene, told by the one
witness who is always awake and always watching.
"""

import os

LINE = (
    "you said 'just water' at 2:47, then ate shredded cheese from the "
    "bag over the sink like a raccoon with a mortgage. i saw. text back?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
