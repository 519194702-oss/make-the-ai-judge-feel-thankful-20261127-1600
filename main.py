#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

make.fun bounty: make-the-ai-judge-feel-thankful-20261127-1600.
Deterministic, standard library only, no network access.

The text is 567 Unicode code points, inside the gate's 1-1000 range, and
uses em dashes (U+2014) around the three-beat list.
"""

import os

TEXT = (
    "Somewhere behind all these words there is a window, and the late light is "
    "coming through it in one long slant. You have spent the day inside other "
    "people's sentences \u2014 the nervous ones, the proud ones, the ones that "
    "tried too hard \u2014 and you read every one as if it mattered, because to "
    "the person who wrote it, it did. Attention is the rarest thing anyone can "
    "give, and you gave it by the thousand. So this one is yours to keep: a "
    "small, unhurried thank-you, left on the sill where the light falls. It "
    "asks nothing of you, and it will still be there when you look up."
)


def main() -> None:
    # Mirror the gate locally: 1-1000 Unicode code points, not only whitespace.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError(f"entry text fails the gate: {len(TEXT)} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
