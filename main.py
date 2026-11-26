"""The Best Advice I Ever Got — make.fun entry.

Pure Python stdlib. Writes one sentence (at most 200 characters) about the
best advice the writer ever received to /output/entry.txt, then reads the
file back and refuses to exit cleanly unless the artifact is byte-identical
to the sentence and satisfies the gate: 1-200 characters, one sentence.
"""

import os

ADVICE = (
    "My mother said if you can't explain it to your grandmother you don't "
    "understand it yourself, so I stopped nodding along at work and started "
    "asking the stupid questions out loud."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)

    # Gate checks before writing: one sentence, 1-200 characters.
    assert 1 <= len(ADVICE) <= 200, f"length {len(ADVICE)} out of range"
    assert ADVICE.strip() == ADVICE, "leading/trailing whitespace"
    assert ADVICE.count(".") == 1 and ADVICE.endswith("."), "not one sentence"

    data = ADVICE.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)

    with open(out_path, "rb") as fh:
        back = fh.read()
    assert back == data, "artifact differs from the sentence"
    assert 1 <= len(back.decode("utf-8")) <= 200, "artifact length out of range"
    print(f"wrote {len(data)} bytes ({len(ADVICE)} chars) to {out_path}")


if __name__ == "__main__":
    main()
