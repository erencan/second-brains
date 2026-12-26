# Karpathy: the LLM wiki

Raw sources go in. Your agent compiles and maintains a wiki you only read.

![Where one note lands in this system](card.svg)

**Pick this if** you read a lot and want an agent to do nearly all of the writing.

**Skip it if** writing the note yourself is how you think.

## What the sources say

- Three layers: raw sources the model never changes, a wiki it owns, and a schema file that sets the rules.
- Three operations: ingest, query and lint. Good answers can be filed back as pages.
- `index.md` lists every page and is read first. `log.md` is an append-only record with a fixed prefix.

## What we adapted for an agent

- "Never miss one" is ours. It answers [a real failure](https://cyrilsimonnet.substack.com/p/my-ai-second-brain-stopped-learning): one wiki had compiled 88 of 1,189 transcripts and still looked healthy four months later.
- Splitting the wiki into sources, pages and answers is ours.

## Try it

```sh
python3 brain.py install llm-wiki ~/notes
```

Or copy [BRAIN.md](BRAIN.md) into your notes folder and tell your agent to follow it. The [example](example) folder shows the [same five notes](../../inputs.md) filed this way.

## Sources

- [Andrej Karpathy, "LLM Wiki"](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

This is an independent write-up of a published pattern. Andrej Karpathy has not reviewed or endorsed it.
