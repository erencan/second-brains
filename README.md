# second-brains

**Install Darwin's second brain. Or Luhmann's. Or da Vinci's. One file each.**

[Türkçe](README.tr.md) · [中文](README.zh.md)

![The same five notes filed in twelve systems, with one note in red](assets/overview.svg)

People solved note-taking long before apps. Each brain here is one short file that teaches your AI agent one of those systems. Put it in a folder, and the agent files, links and reviews your notes that way.

Your notes stay plain Markdown on your disk. Use them with Claude Code, Codex, Cursor or any agent that reads and writes files, and open them in Obsidian or any editor.

## Start

```sh
git clone https://github.com/erencan/second-brains
cd second-brains
python3 brain.py install darwin ~/notes
```

Open your agent in `~/notes` and say: *"Set up my second brain."*

No Python? Copy one [`BRAIN.md`](brains/darwin/BRAIN.md) into your folder and tell the agent to follow it.

## Pick one if you...

<table>
<tr>
<td width="33%" valign="top"><a href="brains/luhmann"><img src="brains/luhmann/card.svg" alt="Luhmann"><br><b>Luhmann</b></a><br>think in long threads</td>
<td width="33%" valign="top"><a href="brains/darwin"><img src="brains/darwin/card.svg" alt="Darwin"><br><b>Darwin</b></a><br>build a case from evidence</td>
<td width="33%" valign="top"><a href="brains/da-vinci"><img src="brains/da-vinci/card.svg" alt="Da Vinci"><br><b>Da Vinci</b></a><br>are curious in every direction</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/locke"><img src="brains/locke/card.svg" alt="Locke"><br><b>Locke</b></a><br>collect quotes and passages</td>
<td width="33%" valign="top"><a href="brains/franklin"><img src="brains/franklin/card.svg" alt="Franklin"><br><b>Franklin</b></a><br>want to change a habit</td>
<td width="33%" valign="top"><a href="brains/aurelius"><img src="brains/aurelius/card.svg" alt="Marcus Aurelius"><br><b>Marcus Aurelius</b></a><br>want a journal that steadies you</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/llm-wiki"><img src="brains/llm-wiki/card.svg" alt="Karpathy's LLM Wiki"><br><b>Karpathy's LLM Wiki</b></a><br>want the agent to write it all</td>
<td width="33%" valign="top"><a href="brains/para"><img src="brains/para/card.svg" alt="PARA"><br><b>PARA</b></a><br>want order by tonight</td>
<td width="33%" valign="top"><a href="brains/gtd"><img src="brains/gtd/card.svg" alt="GTD"><br><b>GTD</b></a><br>have too much to do</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/evergreen"><img src="brains/evergreen/card.svg" alt="Evergreen notes"><br><b>Evergreen notes</b></a><br>like rewriting your ideas</td>
<td width="33%" valign="top"><a href="brains/johnny-decimal"><img src="brains/johnny-decimal/card.svg" alt="Johnny.Decimal"><br><b>Johnny.Decimal</b></a><br>share files with others</td>
<td width="33%" valign="top"><a href="brains/cornell"><img src="brains/cornell/card.svg" alt="Cornell"><br><b>Cornell</b></a><br>have an exam coming</td>
</tr>
</table>

Every folder shows the [same five notes](inputs.md) filed that way, so you can compare before you choose.

## Keep it alive

Second brains rarely break. They quietly stop. One person found that their AI wiki had [compiled 88 of 1,189 transcripts](https://cyrilsimonnet.substack.com/p/my-ai-second-brain-stopped-learning), four months after it stopped. It had still been answering questions well.

```sh
python3 brain.py doctor ~/notes
python3 brain.py doctor ~/notes --card health.svg
```

![A sample health card](assets/health.svg)

That card is our Darwin example after nine months of neglect.

The doctor counts notes stuck in the inbox, notes nothing links to, dead links, notes you have not reviewed, missing sources, and contradictions your agent flagged. It cannot find a contradiction by itself. It runs on your machine, only reads your notes, and puts numbers on the card, never titles.

## What is history and what is ours

Darwin had no inbox folder. Every brain's page keeps *what the sources say* apart from *what we adapted for an agent*, with links. If a claim does not hold up, [tell us](CONTRIBUTING.md).

For living authors, we describe published methods in our own words. None of them has reviewed or endorsed this project.

## Good to know

- `install` never overwrites a file. If you already have an `AGENTS.md` or `CLAUDE.md`, it tells you the line to add.
- Your agent sends what it reads to its model provider. Keep private notes out of the folder, or use a local model.
- Back up the folder, or keep it in Git, before you let any agent edit it.

## Add yours

Which system is missing? See [how to add a brain](CONTRIBUTING.md).

[MIT](LICENSE)
