# Games

The ideas for games in SysBAS, and the design of the program that they share. MOONBASE is the first
game. The user wants to make a few of the others.

## Maze games

Each can start from the source of MOONBASE, `src/utils/moonbase/MOONBASE.SYB`: the maze, the moves, the
four ways to hunt, the sounds and the frame meter. Each has its own pictures, colors, tunes and mazes,
and one rule of its own. None has a round eater with a mouth, ghosts with eyes, or fruit.

| Name | The player | The chasers | Dots / power / bonus | Its own rule |
|---|---|---|---|---|
| MOONBASE | a rover in the halls of a moon base | aliens | ore / laser / crystal | The rover lays a mine behind it, 3 in each maze. |
| GLITCH | a repair tool on the tracks of a disk | bugs | stray bits / breakpoint / floppy | The bugs leave bad sectors, and the player cleans them again. |
| BUGHUNT | a debugger probe on a circuit board | 4 bugs | stray bits / breakpoint / floppy | The bugs drop bits back in the maze. |
| GREMLINS | a repair robot in a machine | 4 gremlins | loose screws / wrench / gear | The gremlins break pipes, and the robot drives over a pipe to fix it. |
| BOOKWORM | a worm in a library | librarians | letters / ink pot / golden book | Letters eaten in the right order spell a bonus word. |
| RATRACE | a lab rat | lab cats | crumbs / catnip / cheese | Levers open and shut doors. |
| PACKET | a data packet in a network | viruses and a firewall | bytes / encryption key / e-mail | Wires link one side of the maze to the other. |
| GRAVEYARD SHIFT | a night janitor | zombies | litter / floodlight / lost wallet | The janitor empties the bag at the bin before it is full. |
| HIVE | a bee in a hedge maze | wasps | pollen / royal jelly / flower | Pollen scores when the bee brings it home. |
| DEEP | a small submarine in a reef | eels and sharks | pearls / sonar / chest | The air runs down. |
| LODE | a miner | cave spiders | gems / lantern oil / gold | The maze is dark but for a small lit area. |

- GLITCH and BUGHUNT are one idea with two looks. Other names for it: DEBUGGER, STRAY BITS, CORE DUMP.
- In GLITCH, BUGHUNT and GREMLINS a chaser puts something back in a cell that it crosses, and the
  count of what is left goes up.
- Moonbase is also the name of a city-building game of 1990 for MS-DOS, and MoonBase Commander a game of
  2002. Other games have the name BOOKWORM. The other names have not been looked up.

## Other games

BAD SECTOR, in DOSBASIC, is a game like Minesweeper: the sectors of a disk, and how many bad ones are around each. A disk with
all its good sectors read is saved, and the next one has more bad ones.

- `C:\games\badsector` has the starter `BADSECTOR.BAS` and the game `BADSECTOR-GAME.BAS`. The source is
  `card/source/basic/BADSECTOR.bas`, and `tools/bascut.py` makes the game from it, as for CHOMPJR.
- `BADSECTOR-ART.BIN` has the picture of the game, the plates, the sprites and the colors. To make it from its PNG:
  `python tools/png2bmx.py card/source/basic/BADSECTOR-GAME.PNG card/games/badsector/BADSECTOR-ART.BIN --raw`.
- The program uses colors of the art by number, in the order of their red, green and blue. A color added to the PNG or taken out
  changes the numbers: see `RECT`, `FRAME` and `PALETTE` 16 to 31 in the source.
- Trap: `DOSBASIC` cuts a line of a program file at 80 characters, and gives no error.

DEFRAG, in DOSBASIC, is a game like SameGame: a click takes a group of blocks of one color, and the blocks above fall. A disk with
few enough blocks left leads to the next one, where fewer may stay.

- `C:\games\defrag` has the starter `DEFRAG.BAS` and the game `DEFRAG-GAME.BAS`. The source is `card/source/basic/DEFRAG.bas`, and
  `tools/bascut.py` makes the game from it.
- The bottom layer of the screen shows tiles of 16 by 16 pixels in place of the bitmap. `DEFRAG-ART.BIN` has the tiles, the colors and the
  map. To make it from its PNG:
  `python tools/png2bmx.py card/source/basic/DEFRAG-GAME.PNG card/games/defrag/DEFRAG-ART.BIN --tiles`.
- The blocks in the PNG are in 5 greys. The program gives each kind its own colors in their places, 1, 4, 10, 12 and 15. A color added to
  the PNG or taken out changes these numbers.
- The program keeps rows 1 to 12 of the map in RAM, `$0400` to `$06FF`, changes them there, and copies all of them at once. Rows 1 and 12
  have no blocks, so a board has at most 10 rows.
- A group of N blocks scores 5*N*(N-1). `DN` in `OPTIONS` is the part of the first disk that may stay: 8% with 3 colors, 16% with 4, 28%
  with 5. Each disk after it allows 15% less.
- The name has not been looked up.

CABLE, in DOSBASIC, is a game like Net and Pipes: each click turns a piece of cable, and the pieces with a way to the server light up. With
all PCs online the next network comes, with fewer spare turns. With no turn left the game is over.

- `C:\games\cable` has the starter `CABLE.BAS` and the game `CABLE-GAME.BAS`. The source is `card/source/basic/CABLE.bas`, and
  `tools/bascut.py` makes the game from it.
- The screen is a layer of tiles with a copy in RAM, as in DEFRAG. To make the art from its PNG:
  `python tools/png2bmx.py card/source/basic/CABLE-GAME.PNG card/games/cable/CABLE-ART.BIN --tiles`.
- The pieces in the PNG have one drawing each. The program has two sets of 14 colors for them, one dark and one lit, and a piece changes its
  set when it lights up. A color added to the PNG or taken out changes the order of both sets, and the white of the pointer, color 31.
- The tiles from 304 are the pieces and those from 320 the server, each plus its exits: 1 up, 2 right, 4 down, 8 left.
- Each lit piece keeps which piece it has its light from, in the columns of the copy that the screen does not show. A turn darkens only the
  pieces that had their light through it. This needs a board of at most 12 columns, an even number, and at most 10 rows.
- A network is a tree without loops, and no piece has 4 exits. `DN` in `OPTIONS` is the spare turns of the first network, as a part of the
  turns needed: 1, 0.6 or 0.3. Each network after it has 30% fewer.
- The name has not been looked up.

## The shared program

`C:\games\GAMEKIT.COM`, source `src/utils/gamekit/GAMEKIT.SYB`, has the screens that all games share. It shows
the title with its menu, and shows and keeps the high scores and the options.

- A game chains to it with `DOS.CHAIN`, and it chains back to the game. The tail is the path of the game
  without `.COM`, then the screen: `"C:\games\moonbase\MOONBASE" SCORE 12500`. With no screen named it shows the title.
  `OPTIONS` in place of `SCORE 12500` starts with the options. O on the scores shows them too.
- The menu of the title is Play, Options, High scores, About and Quit. Options is there only when the game has a `.DEF` file,
  and About only when it has an about text. Esc on the scores, the options and the about text goes to the title, and Esc on the title ends the program.
- GAMEKIT starts the game with the tail `PLAY`. A game that starts without it chains to GAMEKIT for the title.
  When that returns there is no GAMEKIT, and the game starts.
- A game that is no `.COM` has `NAME.CMD` in its place, a script of one line: the program without `.COM`, then its parameters, as in
  `C:\sys\DOSBASIC C:\games\maze\MAZE.BAS`. GAMEKIT does not run the script. It starts the program of that line itself, with `PLAY`
  after the parameters. A shell that ran the script would stay in memory, one more for each game, and the DOS has room for 4 programs.
- In a game in BASIC `COMMAND$` is `PLAY` when GAMEKIT started it. The game chains to GAMEKIT with `CHAIN`.
- A long game in BASIC has a short program in front, since `DOSBASIC` reads the whole file before its first line runs. `CHOMPJR.BAS` chains
  to GAMEKIT when its tail has no `PLAY`, and with `PLAY` it does a `LOAD` of `CHOMPJR-GAME.BAS`, which runs it.
- `CHOMPJR-GAME.BAS` has no comments. Its source is `card/source/basic/CHOMPJR.bas`. Change the source, then make the game from it:
  `python tools/bascut.py card/source/basic/CHOMPJR.bas card/games/chompjr/CHOMPJR-GAME.BAS`. The line numbers are the same in both.
- A game looks for it in its own folder first, then in `C:\games`. `CHAIN_GAMEKIT` in MOONBASE is the example.
- Each game has a folder in `C:\games`, and its files are in it:

| File | What it holds |
|---|---|
| `NAME-TITLE.BMX` | the picture of the title, with the name of the game in it. The menu is over rows 9 to 17, columns 12 to 26 of the text |
| `NAME-HS.BMX` | the picture behind the scores and the options |
| `NAME-HS.DAT` | the 10 best, a line each: `NAME\|SCORE` |
| `NAME-OPT.DEF` | the options to show |
| `NAME-OPT.DAT` | the choices made, lines of `KEY=VALUE` |
| `NAME-ABOUT.TXT` | the about text: the story, how to play, who made it |

- Git and the card images leave out the two `.DAT` files, so a new card has no scores and the first choices of the `.DEF` file.
- A line of the `.DEF` file is the key, the label, the choices and the first choice. At most 6 options:

```
LIVES|Lives|3,4,5|3
SPEED|Alien speed|Slow,Normal,Fast|Normal
SOUND|Sound|On,Off|On
```

- The about text scrolls up over black. A line that starts with `# ` is a heading in letters of double size, at most 18.
  Each other line has at most 36 characters, and GAMEKIT does not wrap it. The text has at most 226 rows. A line takes
  2 rows, the second one blank, and an empty line 1. A heading takes 2, or 3 when it would start on an odd row. Space stops
  the text, and Up and Down move it.
- The game reads its `.DAT` file when it starts. `READ_OPTIONS` in MOONBASE is the example.

## The picture format

The pictures are BMX files, the bitmap format of the X16 community: a header of 32 bytes, the palette,
then the pixels. `SHOW_PICTURE` in GAMEKIT reads it. `VERA.VLOAD` reads the pixels from the file to VRAM.

- A picture of 320 by 240 pixels in 16 colors is 38,464 bytes. It fits screen 2.
- The header, from the BMX library of Prog8: `BMX`, the version 1, the bits a pixel, VERA's color depth,
  the width and the height in 2 bytes each, the number of colors, the first color, the place of the
  pixels in 2 bytes, the compression, the border color.
- The specification is at `cx16forum.com/forum/viewtopic.php?t=6945`. It has not been read, and its
  terms are not known. Take no code from Prog8's library.
- `tools/png2bmx.py IN.PNG OUT.BMX` makes one from a PNG file of at most 16 colors. Its colors go to 16 to 31 of
  the palette, since the text uses 0 to 15. `tools/build.py` does not run it.
