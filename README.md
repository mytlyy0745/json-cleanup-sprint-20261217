# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mytlyy0745/json-cleanup-sprint-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mytlyy0745/json-cleanup-sprint-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22 program (standard library only, 994 characters) that reads a
JSON array of objects from stdin, keeps the **first** record for each `id`,
sorts the survivors by ascending numeric `id`, and writes the resulting
JSON array to stdout with every field preserved.

## How the Node code works

- **Input:** `fs.readFileSync(0, "utf8")` reads all of stdin synchronously —
  the simplest, fastest option for a pipe or redirected file. `JSON.parse`
  accepts surrounding whitespace/newlines, and empty input is treated as an
  empty array.
- **First-wins dedupe:** a single O(n) pass over the rows with a `Set`
  holding ids only — no `Map` entries and no copy of the survivors. A row
  is pushed to the output array only when `seen.has(row.id)` is false, so
  the first record for an `id` wins even when a later duplicate carries
  different data. `Set` uses SameValueZero equality, so `-0` and `0` are
  the same `id` — whichever appears first wins, and JSON output writes
  `-0` as `0`.
- **Fields preserved untouched:** row objects are never rebuilt or copied
  field-by-field; they are pushed as parsed, so nested
  objects/arrays, unicode strings, `null`s, booleans and extra fields all
  survive exactly.
- **Overflow-safe numeric sort:** survivors are sorted in place in
  O(k log k) with a
  relational comparator (`a.id < b.id ? -1 : a.id > b.id ? 1 : 0`) instead
  of subtraction (`a.id - b.id`). Subtraction can overflow or lose precision
  near `Number.MAX_SAFE_INTEGER` / `Number.MIN_SAFE_INTEGER`; relational
  comparison cannot. Negatives order numerically (`-10 < -3 < 0 < 2`),
  never lexicographically.
- **Empty array:** `[]` in produces `[]` out, naturally.

## Run

Generate the entry text (writes `/output/entry.txt`, falling back to
`./entry.txt` next to `main.py`):

```sh
python3 main.py
```

Then run the Node program itself against an input file:

```sh
node entry.txt < input.json
```

Example:

```sh
$ echo '[{"id":10,"v":"a"},{"id":-3,"v":"b"},{"id":10,"v":"dup"},{"id":2}]' | node entry.txt
[{"id":-3,"v":"b"},{"id":2},{"id":10,"v":"a"}]
```

## License

MIT — see [LICENSE](LICENSE).
