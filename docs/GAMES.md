# Games

The ideas for games in SysBAS, and the design of the two programs that they share. MOONBASE is the first
game. The user wants to make a few of the others.

## Maze games

Each can start from the source of MOONBASE, `src/utils/moonbase/MOONBASE.SYB`: the maze, the moves, the
four ways to hunt, the sounds and the frame meter. Each has its own pictures, colors, tunes and mazes,
and one rule of its own. None has a round eater with a mouth, ghosts with eyes, or fruit.

| Name | The player | The chasers | Dots / power / bonus | Its own rule |
|---|---|---|---|---|
| MOONBASE | a rover in moon tunnels | aliens | ore / laser / crystal | The rover lays a mine behind it, 3 in each maze. |
| BAD SECTOR | a repair tool on the tracks of a disk | bugs | stray bits / breakpoint / floppy | The bugs leave bad sectors, and the player cleans them again. |
| BUGHUNT | a debugger probe on a circuit board | 4 bugs | stray bits / breakpoint / floppy | The bugs drop bits back in the maze. |
| GREMLINS | a repair robot in a machine | 4 gremlins | loose screws / wrench / gear | The gremlins break pipes, and the robot drives over a pipe to fix it. |
| BOOKWORM | a worm in a library | librarians | letters / ink pot / golden book | Letters eaten in the right order spell a bonus word. |
| RATRACE | a lab rat | lab cats | crumbs / catnip / cheese | Levers open and shut doors. |
| PACKET | a data packet in a network | viruses and a firewall | bytes / encryption key / e-mail | Wires link one side of the maze to the other. |
| GRAVEYARD SHIFT | a night janitor | zombies | litter / floodlight / lost wallet | The janitor empties the bag at the bin before it is full. |
| HIVE | a bee in a hedge maze | wasps | pollen / royal jelly / flower | Pollen scores when the bee brings it home. |
| DEEP | a small submarine in a reef | eels and sharks | pearls / sonar / chest | The air runs down. |
| LODE | a miner | cave spiders | gems / lantern oil / gold | The maze is dark but for a small lit area. |

- BAD SECTOR and BUGHUNT are one idea with two looks. Other names for it: GLITCH, DEBUGGER, STRAY BITS,
  CORE DUMP.
- In BAD SECTOR, BUGHUNT and GREMLINS a chaser puts something back in a cell that it crosses, and the
  count of what is left goes up.
- Moonbase is also the name of a city-building game of 1990 for MS-DOS, and MoonBase Commander a game of
  2002. Other games have the name BOOKWORM. The other names have not been looked up.

## The shared programs

`HISCORE.COM` shows and keeps the high scores of any game, and `GAMEOPT.COM` its options. Neither is
written. A game starts them with `DOS.EXEC` and gives its own name, and `HISCORE` gets the score too.

- A game looks for the program in its own folder first, then in `C:\sys`.
- The files of a game are in its folder:

| File | What it holds |
|---|---|
| `NAME-HS.BMX` | the picture behind the scores |
| `NAME-HS.DAT` | the 10 best names and scores |
| `NAME-OPT.DEF` | the options to show |
| `NAME-OPT.DAT` | the choices made, lines of `KEY=VALUE` |

- A line of the `.DEF` file is the key, the label, the choices and the first choice:

```
LIVES|Lives|3,4,5|3
SPEED|Ghost speed|Slow,Normal,Fast|Normal
SOUND|Sound|On,Off|On
```

- Proposed, not agreed: a third program, `GAMETITLE.COM`, shows the picture `NAME-TITLE.BMX` and a menu: Play,
  Options, High scores, Quit. It ends with the choice as its exit code, and the game starts the program
  for that choice. At most 4 programs run one inside another, so the title does not start them itself.
- **Trap.** `EXEC` gives the game its RAM back, but not VRAM. The game draws its screen again after it.

## The picture format

The pictures are BMX files, the bitmap format of the X16 community: a header of 32 bytes, the palette,
then the pixels. 6502DOS has no reader for it yet. `VERA.VLOAD` reads the pixels from the file to VRAM.

- A picture of 320 by 240 pixels in 16 colors is 38,464 bytes. It fits screen 2.
- The header, from the BMX library of Prog8: `BMX`, the version 1, the bits a pixel, VERA's color depth,
  the width and the height in 2 bytes each, the number of colors, the first color, the place of the
  pixels in 2 bytes, the compression, the border color.
- The specification is at `cx16forum.com/forum/viewtopic.php?t=6945`. It has not been read, and its
  terms are not known. Take no code from Prog8's library.
- A tool for the PC that makes a BMX file from a PNG file is still to write.
