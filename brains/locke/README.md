# Locke: the indexed commonplace book

Collect passages under headings and find any of them from a two-page index.

![Where one note lands in this system](card.svg)

**Pick this if** you collect quotes, recipes, cases or sayings and want them back word for word.

**Skip it if** you want ideas to link to each other. Try Luhmann.

## What the sources say

- He published the method in French in 1685. An English translation followed in 1706, after his death.
- A two-page index at the front lists each letter with the vowels that can follow it, and points to a page.
- To file under *Epistola* you look up E.i, go to that page, and write the passage under its heading.
- He had used it on his own notes for about 25 years.

## What we adapted for an agent

- One file per heading replaces the shared page per letter pair.
- The inbox, `Me:` and the monthly merge are ours. So is the rule for headings with no later vowel.

## Try it

```sh
python3 brain.py install locke ~/notes
```

Or copy [BRAIN.md](BRAIN.md) into your notes folder and tell your agent to follow it. The [example](example) folder shows the [same five notes](../../inputs.md) filed this way.

## Sources

- [The Public Domain Review, "John Locke's Method for Common-Place Books (1685)"](https://publicdomainreview.org/collections/john-lockes-method-for-common-place-books-1685/)
