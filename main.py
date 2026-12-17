"""Write the JSON cleanup program (Node.js 22) to /output/entry.txt."""

import os

ENTRY = '''const fs = require("node:fs");

// Read the whole input: it is one valid JSON array of records.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass, keeping only the first record seen for each id:
// the Map gives O(1) lookup per record, so deduping is O(n).
// Later duplicates are dropped whole, so every field of the
// surviving record is preserved exactly as it arrived.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort numerically, not as strings, so negatives and large
// safe integers order correctly. Comparing with < and >
// also avoids any subtraction-overflow concern.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array, nothing else.
process.stdout.write(JSON.stringify(cleaned));
'''


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
