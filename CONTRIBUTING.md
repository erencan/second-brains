# Add a brain

A brain earns its place when it files a note somewhere no other brain here would.

1. Copy an existing folder in `brains/` and rename it.
2. Write `BRAIN.md` in at most 100 lines. Keep the house rules at the end word for word.
3. File the [same five notes](inputs.md) in `example/`. Add nothing the notes do not say.
4. In `README.md`, keep "What the sources say" apart from "What we adapted for an agent". Every line in the first part needs a source a reader can open.
5. Add a picture to `tools/draw.py` and run it. The slug note is always the red mark.
6. Run `python3 -m unittest discover -s tests`. Update the brain count in the test.

For a living person, describe only a method they published, in your own words, and link to it. Do not imitate their voice or suggest they approve.

Found a claim the source does not support? Open an issue with the link. Those come first.

## Settings the doctor reads

These go in the front matter of `BRAIN.md`.

| Key | Meaning |
| --- | --- |
| `inbox` | folders where unprocessed notes wait |
| `inbox_days` | how long a note may wait |
| `raw` | folders of saved files; each must be named in some note's `source:` |
| `review_days` | how long a note may go without `reviewed:` |
| `sourced` | folders where every note needs a `source:` |
| `links` | `notes`: each note links to another. `index`: a link from the index is enough. `off`: links are not checked |
