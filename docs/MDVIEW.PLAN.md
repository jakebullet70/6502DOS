# MDVIEW plan: a Markdown viewer

MDVIEW shows a Markdown file as formatted text, a page at a time, on the DOS's text screen of 80 columns
and 30 rows. Nothing of it is built. Sizes and times are estimates until a step is built.

The program is `src/dos/MDVIEW.SYB`, which the build compiles to `card/sys/MDVIEW.COM`. It is SysBAS with
no asm and takes no ROM space. Ask the user before a step uses asm.

## Decided

The user chose these on 2027-01-01:

- Colors only: the DOS's letters and its text screen. Bold and italic are colors.
- A program of its own. `VIEW` starts it for a `.MD` file.
- The first version has tables, links, a list of contents and pictures.
- A table that is too wide wraps inside its cells.

## The command

```
MDVIEW file[#heading]
MDVIEW -H
```

| Exit code | When |
|---|---|
| 0 | the user ended it |
| 1 | the file does not open; the DOS's error message is printed |
| 4 | no file name; `Required parameter missing` is printed |

- It is for the command line, not for scripts.
- A file of any name is shown as Markdown.
- With `#heading` it starts at that heading.
- `-H` or `-?` runs `HELP MDVIEW`.

`VIEW` changes in two ways:

- A file name that ends in `.MD`, in any case, chains to `MDVIEW.COM` in the folder of `VIEW`. With no
  `MDVIEW.COM` there, `VIEW` shows the file itself.
- `VIEW -R file` shows the file as it is, `.MD` too.

`VIEW` chains and does not `exec`, so only one of the two is in memory. `V` in XT runs `VIEW`, and so gets
MDVIEW with no change in XT.

## What it shows

| Markdown | On the screen |
|---|---|
| `# ` to `###### ` | the heading color. A line of `═` under level 1 and of `─` under level 2, as long as the text |
| lines of text | one paragraph, wrapped at words to 78 columns, with 1 free column on each side |
| two spaces or `\` at the end of a line | a new row in the paragraph |
| `- `, `* `, `+ ` | a bullet: `■`, `·` or `-` by level. Wrapped rows line up with the text |
| `1. ` | the number as it is typed |
| `- [ ]`, `- [x]` | `[ ]` and `[√]` |
| `> ` | a `│` on the left, one for each level |
| ```` ``` ```` or `~~~` | the lines as they are, in the code color, with no wrap. Left and Right move them sideways |
| 4 spaces after an empty line, outside a list | the same as a fence |
| `---`, `***`, `___` | a line across the page |
| `**bold**`, `__bold__` | the bold color |
| `*italic*`, `_italic_` | the italic color |
| `~~gone~~` | the color of the lines and borders |
| `` `code` `` | the code color |
| `[text](address)` | the text in the link color |
| `![text](address)` | a row of its own: `[Picture: text]`, a link |
| a table | a box, see below |
| `\*` and the like | the character after the `\` |
| `&lt;`, `&gt;`, `&amp;`, `&nbsp;` | `<`, `>`, `&`, a space |

- A `_` inside a word is a `_`: `BUFFER_SIZE` stays whole.
- A mark with no partner in its paragraph shows as it is typed.
- The text is UTF-8. A character that CP437 has shows as that one. The long dashes show as `─`, curly quotes as
  straight ones, and `…` as `...`. Any other shows as `?`.

Not taken: HTML, which shows as it is typed, headings underlined with `===`, footnotes, links with the address
elsewhere in the file, colors for program text, the mouse, and editing.

## The keys

| Key | What it does |
|---|---|
| Up, Down | one row |
| PgUp, PgDn, Space | a page |
| Home, End | the start and the end of the file |
| Left, Right | moves code sideways, 8 columns. Other text stays |
| Tab, Shift+Tab | the next link on the page, the one before |
| Enter | opens the link picked |
| Backspace | back to the place the last link was opened from |
| C | the contents |
| F, `/` | asks for a text and finds it from the top of the page on, in any case |
| N | the next place that has it |
| Q, Esc | ends the program |

The footer is the last row: the file name, how far down the file the page is, in percent, and the main keys. With
a link picked it shows the address of the link.

The keys are those of `VIEW`, but for `W`: text always wraps.

## The colors

The theme that the registry key `THEME` names gives the text and the background, its `CONSOLE` color, and the
footer, its `STATUS` color, as in `VIEW`. A theme has no colors for headings or links, so MDVIEW has two
sets of its own. The background picks the set.

| Part | On a dark background | On a light background |
|---|---|---|
| heading | yellow | red |
| bold | white | black |
| italic | light green | purple |
| code | green | brown |
| link | cyan | dark gray |
| lines, borders | gray | dark gray |
| the link picked, a text found | the text's colors, reversed | the same |

The user checks the colors by eye in step 1, with the themes DARK, LIGHT and GRAY.

## Tables

- A table is a row with `|`, then a row of `---`, then more rows. `:` in that row sets left, middle or right.
- `\|` in a cell is a `|`.
- MDVIEW reads the whole table once for the widest text of each column. When the table fits, the columns
  have those widths.
- When it does not fit, a column that is narrower than an even share of the room keeps its width, and the others
  share what is left. Their cells wrap at words. A word longer than its column is cut and goes on below.
- With wrapped cells there is a line between the rows. Without, only under the first row.
- A table has at most 20 columns. Over 10 columns the cells have no blanks beside the borders.

The widest table of the docs in this repo has 18 columns, the longest cell 671 characters, and the
longest table 147 rows.

## Links

| Address | Enter |
|---|---|
| `#heading` | goes to the heading |
| `FILE.md`, `FILE.md#heading` | shows that file |
| `FILE.bmx` | runs `BMXVIEW`, and comes back to the page |
| `http:`, `https:`, `mailto:` | says `Not on this card` in the footer |
| any other file | runs `VIEW`, and comes back to the page |

- An address starts from the folder of the file that is shown. `/` is `\`, and `%20` is a space.
- The name of a heading in an address is that of GitHub: small letters, `-` for a space, and no other marks than
  `-` and `_`. The second heading with the same name has `-1` after it.
- A file or a heading that is not there gives a message in the footer, and the page stays.
- Backspace goes back 16 links at most. The oldest is dropped.
- A page has at most 32 links that Tab can pick.
- The pictures in the docs of this repo are PNG files. `BMXVIEW` shows only BMX. For `NAME.png` MDVIEW
  looks for `NAME.BMX` in the same folder.

## Contents

`C` shows the headings of the file in place of the page, each moved 2 columns to the right for its level.
The heading above the top of the page is picked at the start. Up, Down, PgUp, PgDn, Home and End move,
Enter goes to the heading, and `C` or Esc goes back to the page.

## How it works

### Blocks

MDVIEW never holds the whole file. It reads a block at a time and lays it out when it is shown. A block is a
paragraph, a heading, an item of a list, a line of code, a row of a table, or a line across.

- A block is at most 4,095 characters. A longer one goes on as the next block, cut at a space.
- The block is in one RAM bank: its characters from `$A000`, and the style of each from `$B000`. The marks
  are gone from it. A match of the find and a link are styles too.
- The top of the page is the place of a block in the file and a row in that block. There are no line numbers,
  since those would need the whole file laid out.
- A row goes to the screen in runs of one style.

### Places to start from

The reader cannot go backward, and it must know whether a line is in a fence, a list or a table. So a RAM bank keeps
places that it can start from:

- each heading, with its level
- the first empty line, outside a fence and a list, that is 2 KB or more after the last place

PgUp, Up and Back start at the last place before the page and read forward. The list grows as the reader
goes down the file. Contents, End, and a link to a heading scan the rest of the file for it first. That scan looks
only at the start of each line.

A bank has room for 2,048 places of 4 bytes: 3 for the place in the file, 1 for the level.

### Memory

| What | Takes |
|---|---|
| The program | about 15 KB of the 38 KB from `$0801` to `$9EFF`. About 23 KB stay free |
| RAM banks | 4, which is 32 KB: the block, the places, the links of the page, the places to go back to |
| ROM | none |

`VIEW` grows by about 200 bytes.

### Speed

None of this is measured. The aims are:

| What | Aim |
|---|---|
| The first page | 1 s |
| PgDn, Down | 0.5 s, 0.1 s |
| PgUp | 1 s |
| The first `C` in `docs/GUIDE.md`, 36 KB | 3 s |

Step 1 measures the first page and PgDn. When they miss the aim by far, the plan stops there for a decision.

## Steps

Each step is one part and follows the working rule at the top of `docs/HANDOFF.md`.

| Step | What | Bytes, about |
|---|---|---|
| 1 | the reader, the blocks, the styles, the colors, paging down and up, the footer. Tables show as typed | 7,000 |
| 2 | find and next | 1,000 |
| 3 | tables | 3,000 |
| 4 | links to headings and files, and Back | 2,500 |
| 5 | the contents | 800 |
| 6 | pictures and other files through `BMXVIEW` and `VIEW` | 400 |
| 7 | `VIEW` starts MDVIEW, and `-R` | 200, in `VIEW` |
| 8 | the topic in `HELP.HLP`, `docs/GUIDE.md`, `docs/REFERENCE.md`, `docs/PLAN.md` section 8, `README.md` | |

The files to try each step on:

- `README.md`: paragraphs of 640 characters, tables of 2 columns with long cells.
- `docs/GUIDE.md`: 70 headings, pictures, code.
- `docs/REFERENCE.md`: 319 headings and the most links.
- `docs/PLAN.md`: 117 KB, lists in lists.
- `docs/API.md`: a table of 8 columns with long cells.

## Open

- Which `.MD` files go on the card. It has none now. The proposal is `GUIDE.MD` and `REFERENCE.MD` in `C:\sys\docs`,
  copied by the build, with the pictures of the guide as BMX files.
