# Johnny.Decimal: a number for everything

Every item gets a short number, so you always know where it is.

![Where one note lands in this system](card.svg)

**Pick this if** you share files with other people or keep the same things in several apps.

**Skip it if** your subjects change every month.

## What the sources say

- An ID is two digits, a decimal point and two digits, such as 15.22. The first pair is the category and the second is the item.
- There are no more than ten areas, and no more than ten categories in each.
- Items are numbered in the order they are created, and an index ties the system together.

## What we adapted for an agent

- Notes are files with a number. The original uses numbered folders, which works too.
- The limit of five areas at the start and the monthly comparison are ours.

## Try it

```sh
python3 brain.py install johnny-decimal ~/notes
```

Or copy [BRAIN.md](BRAIN.md) into your notes folder and tell your agent to follow it. The [example](example) folder shows the [same five notes](../../inputs.md) filed this way.

## Sources

- [Johnny.Decimal, introduction](https://johnnydecimal.com/documentation/introduction)
- [Johnny.Decimal, areas and categories](https://johnnydecimal.com/concepts/areas-categories/)

This is an independent write-up in our own words. The makers of Johnny.Decimal have not reviewed or endorsed it.
