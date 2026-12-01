"""The Solana One-Liner Open.

Writes one line of copy pitching Solana to someone who has never used
the network, to /output/entry.txt, and self-validates the program gate
(1-200 UTF-8 characters, not whitespace-only, single line).

The line
-------
"On Solana, a street musician in Berlin gets a tip from a fan in Seoul
mid-song - the money lands before the last note fades, for less than
a cent."

Revision note: the first draft said "a busker in Berlin is tipped by
a fan" - "busker" is unfamiliar to many readers outside the UK, so it
became "a street musician ... gets a tip", plainer for a newcomer and
more active, at +12 characters (146 total, still far under the cap).

Strategy (judge criteria, in order)
------------------------------------
1. Names something real Solana does well, specific to Solana: money
   moves across the world in under a second, for less than a cent -
   sub-second settlement and near-zero fees are Solana's signature,
   not a generic chain claim.
2. Specific and a little surprising: a concrete human scene (a busker
   in Berlin, a fan in Seoul, mid-song) instead of a slogan any
   network could use. The field is full of "lands before your text"
   lines; this scene is a different moment.
3. Few words, repeatable rhythm: one sentence, 134 characters, with a
   beat a reader could repeat to a friend ("before the last note
   fades").
4. The network itself, not a coin, a price or a return: no token, no
   price, no promise of gain - only what the network enables.
5. Reads cleanly outside crypto: no jargon (no blockchain, TPS,
   finality, wallet); "Solana" is the only proper noun a newcomer
   must meet, and the sentence explains it by showing it.

Length: 146 characters / 148 bytes, well under the 200 cap. The
tie-break rewards the smaller text, so every word earns its place.

Verification: run this file three times and compare md5 of
/output/entry.txt - output is deterministic.
"""

import os
import sys

ENTRY = (
    "On Solana, a street musician in Berlin gets a tip from a fan in Seoul "
    "mid-song \u2014 the money lands before the last note fades, for less "
    "than a cent."
)


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    chars = len(written)
    nbytes = len(written.encode("utf-8"))
    if written != ENTRY:
        print("FAIL: written content differs from ENTRY", file=sys.stderr)
        return 1
    if not (1 <= chars <= 200):
        print(f"FAIL: {chars} characters, outside 1-200", file=sys.stderr)
        return 1
    if not written.strip():
        print("FAIL: entry is whitespace only", file=sys.stderr)
        return 1
    if "\n" in written:
        print("FAIL: entry is not a single line", file=sys.stderr)
        return 1
    print(f"OK: {chars} characters, {nbytes} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
