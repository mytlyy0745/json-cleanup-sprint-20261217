#!/usr/bin/env python3
"""Write the judged Node.js program text to /output/entry.txt.

The entry is a Node.js 22, standard-library-only program that reads a
JSON array of objects from stdin, keeps the first record for each id,
sorts survivors by ascending numeric id, and writes the resulting
JSON array to stdout with every field preserved.
"""

import os

ENTRY = r"""// JSON Cleanup Sprint - Node.js 22, stdlib only.
// stdin: JSON array. Keep FIRST record per id, sort by
// ascending numeric id, write JSON array to stdout.
const fs = require("node:fs");
// Sync read suits a pipe; trim drops surrounding space/BOM,
// and empty input acts as [].
const text = fs.readFileSync(0, "utf8").trim();
const rows = text ? JSON.parse(text) : [];
// O(n) dedupe: Set holds ids only; `has` makes the first
// record win even if a duplicate differs. SameValueZero:
// -0 and 0 are one id, first of them wins (JSON writes -0
// as 0). Rows untouched: nested/unicode/null fields kept.
const seen = new Set(), out = [];
for (const row of rows)
  if (!seen.has(row.id)) { seen.add(row.id); out.push(row); }
// O(k log k) in-place sort. Relational, not a.id-b.id: no
// overflow/precision loss at MAX/MIN SAFE_INTEGER;
// negatives sort numerically, never as text.
out.sort((a, b) => a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
process.stdout.write(JSON.stringify(out) + "\n");
"""


def main() -> None:
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} chars):")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
