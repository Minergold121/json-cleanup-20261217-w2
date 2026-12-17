"""Entry for the make.fun "JSON Cleanup Sprint" bounty.

Writes one text to /output/entry.txt: the source of a Node.js 22
program that keeps the first record per id, sorts survivors by
ascending numeric id, and preserves every field.
"""

import os

ENTRY_TEXT = """\
// JSON cleanup - Node.js 22, standard library only.
// Reads a JSON array from stdin, keeps the first record per id,
// sorts survivors by ascending numeric id, and writes the JSON
// array to stdout with every field preserved. Input is valid;
// ids are safe integers, negatives allowed; later duplicates
// with different data are dropped.
const { readFileSync } = require("node:fs");

const records = JSON.parse(readFileSync(0, "utf8"));

// One pass indexed by id: first per id wins, kept whole. O(n).
const seenIds = new Set();
const survivors = [];
for (const record of records) {
  if (!seenIds.has(record.id)) {
    seenIds.add(record.id);
    survivors.push(record);
  }
}

// Numeric comparison (not string order, not subtraction), so negative
// and large safe-integer ids order exactly. O(m log m).
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

// One JSON array on stdout, nothing else; [] in, [] out.
process.stdout.write(JSON.stringify(survivors) + "\\n");
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
