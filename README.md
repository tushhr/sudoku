# Sudoku Variant Examples

A small, solved example for every sudoku variant: the full rules, tags, a penpa link to solve it online,
and the puzzle and solution as images.

Useful when you're writing an instruction booklet, teaching a new variant, or just want to see what
"Rossini" or "X-Sums" actually looks like.

**[Browse the examples →](https://tushhr.github.io/sudoku)** · Looking for other logic puzzles?
They have their own page: **[tushhr.github.io/puzzle](https://tushhr.github.io/puzzle)**

## What you'll find

- **199 examples** across 6x6, 8x8 and 9x9 sizes
- **Rules** written out in full for each size
- **Tags** like `math`, `line`, `parity` or `outside`, to find variants of the same kind
- **Images** in SVG, and PNG at 1×, 2× or 4× straight from the page
- **A penpa link** for each example, in contest mode with an A/B answer key

## How it's organised

Every variant and size has its own folder:

```
puzzles/
  killer-sudoku-9x9/
    meta.json        name, rules, tags, penpa link, answer key, source
    puzzle.svg       the puzzle
    solution.svg     the solved puzzle
```

A `meta.json` looks like this:

```json
{
  "slug": "killer-sudoku-9x9",
  "name": "Killer Sudoku 9x9",
  "variant": "Killer Sudoku",
  "size": "9x9",
  "variant_key": "killer",
  "rules": "Place a digit from 1 to 9 into each empty cell ...",
  "tags": ["math"],
  "short_link": "https://logicmastersindia.com/s/m4l-tgc-t6g",
  "penpa_link": "https://swaroopg92.github.io/penpa-edit/?m=solve&p=...",
  "answer_key": {
    "A": { "row": 1, "digits": "925634718" },
    "B": { "row": 9, "digits": "671943852" }
  },
  "source": { "booklet": "SM_202502_IB", "date": "2025-02-28" }
}
```

To use the data in your own project, read the `meta.json` files directly. Tag names and their meanings
are in [`data/tags.json`](data/tags.json).

## Contributing

Know a variant that's missing, or have a better example? Add it with a pull request: one folder with a
`meta.json` and two images. No coding needed. [CONTRIBUTING.md](CONTRIBUTING.md) walks you through it.

## Running the page locally

You don't need this to contribute. It's only for working on the page itself.

The page is a single `index.html` that loads one file, `data/site.json`, the list of every puzzle. A short
Python script builds that list from the `meta.json` files, because a web page can't list a folder by itself:

```bash
python3 tools/build_site.py
python3 -m http.server
```

Then open http://localhost:8000. (Opening `index.html` straight from disk won't work: browsers block it
from loading other files.) On GitHub all of this happens automatically on every merge.

## Thanks

This project began as volunteer work for **[Logic Masters India](https://logicmastersindia.com)**. It grew
into this page so the examples are easier to browse and anyone can add to them.

- **[Logic Masters India](https://logicmastersindia.com)** for the instruction booklets, puzzles and penpa
  links this collection is built from.
- **[vopani/sudokuib](https://github.com/vopani/sudokuib)** for the rules wording and the tag list.
- **[swaroopg92/penpa-edit](https://github.com/swaroopg92/penpa-edit)**, the editor every puzzle and image
  here is made with.

## License

**Puzzles, rules text and images:** free to use, as long as you credit this repository
(link to https://github.com/tushhr/sudoku).

**Code** (`index.html` and `tools/`): [MIT License](LICENSE).
