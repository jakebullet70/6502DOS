GAMEKIT

GAMEKIT.COM has the screens that all games on this card share: the title
with its menu, the options, the 10 best scores and the about text. A game
gives it pictures and text files, and needs no code for these screens. The
game can be in SysBAS or in BASIC.


HOW IT WORKS

1. The game starts, finds no PLAY in its parameters, and chains to GAMEKIT.
2. GAMEKIT shows the title. Play starts the game again, with PLAY.
3. The game reads the choices of the options and runs.
4. When it is over, the game chains to GAMEKIT with the score. GAMEKIT asks
   for a name when the score is one of the 10 best, and saves it.

Only one of the two is in memory at a time.


TO START IT

  C:\games\GAMEKIT game                 the title
  C:\games\GAMEKIT game SCORE 12500     the scores, with a new one
  C:\games\GAMEKIT game OPTIONS         the options

"game" is the path of the game without its ending, such as
C:\games\moonbase\MOONBASE. A score is a whole number, 0 to 4294967295.


THE FILES OF A GAME

Each game has a folder in C:\games. For a game with the name MAZE, these
files are in C:\games\maze:

  MAZE.COM         the game, or MAZE.CMD for a game in BASIC
  MAZE-TITLE.BMX   the picture of the title, with the name of the game
  MAZE-HS.BMX      the picture behind the scores and the options
  MAZE-OPT.DEF     the options
  MAZE-ABOUT.TXT   the about text

Only the first is needed. Without a picture the screen is black. Without
MAZE-OPT.DEF or MAZE-ABOUT.TXT the menu has no Options or no About.

GAMEKIT makes these two:

  MAZE-HS.DAT      the scores, lines of NAME|SCORE
  MAZE-OPT.DAT     the choices made, lines of KEY=CHOICE

Delete them to clear the scores, or to go back to the first choices.


THE PICTURES

A picture is a BMX file of 320 by 240 pixels in 16 colors, not packed. Its
colors start at color 16 of the palette, since the text uses 0 to 15. On a
PC, tools/png2bmx.py of the 6502DOS sources makes one from a PNG file.

The menu is over rows 9 to 17 and columns 12 to 26 of the text, which is
pixels 96 to 215 across and 72 to 143 down. Keep that part of the title
plain.


THE OPTIONS

MAZE-OPT.DEF has a line for each option, at most 6: the key, the label, the
choices and the first choice.

  LIVES|Lives|3,4,5|3
  SPEED|Speed|Slow,Normal,Fast|Normal
  SOUND|Sound|On,Off|On

A label has at most 14 characters, a choice 10 and a line 90. The game
finds LIVES=3, SPEED=Normal and SOUND=On in MAZE-OPT.DAT. There is no such
file before the player opens the options, so the game needs first choices of
its own.


THE ABOUT TEXT

A line that starts with # and a space is a heading in big letters, at most
18. Each other line has at most 36 characters, and GAMEKIT does not wrap
it. The text has at most 226 rows: a line takes 2, an empty line 1, and a
heading 2 or 3.


A GAME IN BASIC

MAZE.CMD has one line, the program that runs the game and its parameters:

  C:\sys\DOSBASIC C:\games\maze\MAZE.BAS

MAZE.BAS starts like this:

  10 IF COMMAND$="PLAY" THEN GOTO GAME
  20 CHAIN "C:\games\GAMEKIT.COM","C:\games\maze\MAZE"
  30 GAME: REM THE GAME STARTS HERE

It ends like this, with the score in Q:

  900 CHAIN "C:\games\GAMEKIT.COM","C:\games\maze\MAZE SCORE"+STR$(Q)

This reads the options. The first OPEN makes the file when there is none:

  500 OPTIONS: LM=3: A$="C:\games\maze\MAZE-OPT.DAT"
  510 OPEN 1,A$,2: CLOSE 1: OPEN 1,A$
  520 CHOICE: INPUT#1,A$
  530 IF A$="LIVES=4" THEN LM=4
  540 IF A$="LIVES=5" THEN LM=5
  550 IF ST=0 THEN CHOICE
  560 CLOSE 1: RETURN

DOSBASIC reads a whole file before its first line runs. For a long game,
make MAZE.BAS short, and LOAD the game from a second file at line 30.


A GAME IN SYSBAS

  #INCLUDE "DOS.SYI"
  #INCLUDE "HEAP.SYI"
  #INCLUDE "ARGS.SYI"

  CONST KIT$ = "C:\games\GAMEKIT.COM"

  IF ARGS.PARAMETER() <> "PLAY" THEN
    DOS.CHAIN(KIT$, " C:\games\maze\MAZE")
  ENDIF
  ' The game is here.
  DOS.CHAIN(KIT$, " C:\games\maze\MAZE SCORE" + STR$(SCORE))

The second text starts with a space. DOS.CHAIN comes back only when it
cannot start GAMEKIT, and the game then runs without a title.


BEFORE THE GAME CHAINS

- Stop the sounds, and turn the sprites and the mouse off.
- Put back the colors and the letters that the game changed.
- Wait until Esc is up. GAMEKIT takes an Esc that is still down as its own,
  and Esc on the title ends the program.


THE KEYS

  Title     Up and Down, then Enter or Space. Esc ends the program
  Options   the arrows. Space saves and plays, Esc saves and goes back
  Scores    Space plays, O shows the options, Esc shows the title
  About     Space stops the text, Up and Down move it, Esc shows the title


EXAMPLES

  C:\source\basic\CHOMPJR.bas              BASIC, with C:\games\chompjr
  C:\source\basic\BADSECTOR.bas            BASIC, with C:\games\badsector
  C:\source\sysbas\MOONBASE\MOONBASE.SYB   SysBAS, with C:\games\moonbase
  C:\source\sysbas\GAMEKIT\GAMEKIT.SYB     GAMEKIT itself
