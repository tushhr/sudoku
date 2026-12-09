# Contributing

Thanks for helping out! You can add a **new variant**, or a **better example** for one that's already here.
Either way it's one folder with three files, and **you don't need to know how to code**. You can do all of
it on the GitHub website.

- [Before you start](#before-you-start)
- [1. Make the puzzle in penpa](#1-make-the-puzzle-in-penpa)
- [2. Create the folder](#2-create-the-folder)
- [3. Add the images](#3-add-the-images)
- [4. Fill in meta.json](#4-fill-in-metajson)
- [5. Open a pull request](#5-open-a-pull-request)
- [Checking on your own computer (optional)](#checking-on-your-own-computer-optional)
- [Small fixes](#small-fixes)

## Before you start

- **Search [the page](https://tushhr.github.io/sudoku)** to make sure the variant and size aren't there yet.
- **Use a puzzle you're allowed to share**: your own, or one whose author has agreed to it.
  Everything here can be reused by others with credit to this repository (see the [README](README.md#license)),
  so only add puzzles that are fine to share that way.
- **Keep it small**: an example teaches the rule, it isn't a challenge. 6x6 and 9x9 are both welcome.

## 1. Make the puzzle in penpa

Set the puzzle up in [penpa-edit](https://swaroopg92.github.io/penpa-edit/), then:

1. Mark the answer lines with **A** and **B** (one row or column each). Solvers type these to check their answer.
2. Create the **solving link in contest mode**. This is the link that goes in `penpa_link`.
3. If you can, make a **short link** for it. The LMI shortener (`logicmastersindia.com/s/...`) is preferred,
   but any short link works (TinyURL, etc.). It's optional.

## 2. Create the folder

On GitHub, open the `puzzles` folder and choose **Add file → Create new file**. Type the folder name,
then `/meta.json`, for example:

```
killer-sudoku-9x9/meta.json
```

The folder name is the **slug**: lowercase words joined by `-`, ending with the size.

Replacing an existing example? Open that folder and edit its files instead.

## 3. Add the images

Export the puzzle from penpa as **SVG** and upload two files to your folder
(**Add file → Upload files**):

| File | What it shows |
|---|---|
| `puzzle.svg` | the puzzle, with only the givens and clues |
| `solution.svg` | the same puzzle, solved (optional, but please add it if you can) |

Only these two images and `meta.json` go in the folder. No PNGs: the page makes those from the SVG.

## 4. Fill in meta.json

Copy this into your `meta.json` and change the values:

```json
{
  "slug": "killer-sudoku-9x9",
  "name": "Killer Sudoku 9x9",
  "variant": "Killer Sudoku",
  "size": "9x9",
  "variant_key": "killer",
  "rules": "Place a digit from 1 to 9 into each empty cell in the grid so that each digit appears exactly once in each row, column and 3x3 outlined box. The number at the top-left corner of each cage is the sum of digits inside the cage. Digits do not repeat within a cage.",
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

### Must have

| Field | What goes in it |
|---|---|
| `slug` | the folder name |
| `name` | variant and size, as shown on the page: `Killer Sudoku 9x9` |
| `variant` | the variant without the size: `Killer Sudoku` |
| `size` | `6x6`, `8x8`, `9x9`, ... |
| `rules` | the complete rules for this size. Write them out; don't say "standard sudoku rules apply" |
| `tags` | one or more tags from [`data/tags.json`](data/tags.json) |
| `penpa_link` | the full penpa link, saved in **contest mode** |
| `source` | where the puzzle comes from: `booklet` (booklet or contest name) and `date` (`YYYY-MM-DD`) |

### Nice to have

| Field | What goes in it |
|---|---|
| `short_link` | a short link to the same puzzle. LMI shortener preferred, any other is fine |
| `answer_key` | the A and B answers, see below |
| `variant_key` | the variant in lowercase letters and digits only, without "sudoku": `killer`, `12differencepairs` |

### The answer key

For each of A and B, write where the line is and the digits along it:

```json
"answer_key": {
  "A": { "row": 4, "digits": "236541" },
  "B": { "column": 2, "digits": "615342" }
}
```

- Rows and columns are counted from 1. Rows read left to right, columns top to bottom.
- A and B can each be a row or a column.
- For grids without plain rows and columns (hex, curved shapes), leave out `row` / `column` and keep only `digits`.

## 5. Open a pull request

When you save your files on GitHub, choose **Create a new branch and start a pull request**, then fill in
the short checklist.

**An automatic check runs on every pull request.** It looks at your folder and, if something's off, tells
you exactly what to fix: a missing field, a tag that doesn't exist, a penpa link that isn't in contest mode,
and so on. Fix it in the same pull request and the check runs again. Once it's merged, the page updates on
its own.

## Checking on your own computer (optional)

If you have Python 3 installed, you can run the same check before opening the pull request:

```bash
python3 tools/validate.py
```

And see your puzzle on the page:

```bash
python3 tools/build_site.py
python3 -m http.server
```

Then open http://localhost:8000 and search for your variant. If you don't have Python, skip this: the
pull request check does the same thing.

## Small fixes

Spotted a typo in a rule, a wrong tag or a broken link? Open that `meta.json` on GitHub, click the pencil
icon, fix it and propose the change. For changes to the page itself (`index.html`), open an issue first so
we can talk it through.
