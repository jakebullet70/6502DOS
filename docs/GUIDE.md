# 6502DOS: User's Guide

6502DOS is a DOS for the Commander X16. It has a prompt like the one of MS-DOS, a file manager, a text editor, a BASIC
and a database. This book shows how to use them, step by step, and how to make the system your own.

You need no other book. When you know MS-DOS, BASIC or dBASE, go to the chapter you need.

| Part | Chapters |
|---|---|
| **DOS** | [1. The prompt](#1-the-prompt) - [2. Files and folders](#2-files-and-folders) - [3. Read and search a text](#3-read-and-search-a-text) - [4. Write a text: TED](#4-write-a-text-ted) - [5. The file manager: XT](#5-the-file-manager-xt) - [6. Zip files and backups](#6-zip-files-and-backups) - [7. The clock, the card and the network](#7-the-clock-the-card-and-the-network) - [8. Scripts](#8-scripts) |
| **BASIC** | [9. Your first program](#9-your-first-program) - [10. The language](#10-the-language) - [11. A game](#11-a-game) - [12. Draw](#12-draw) - [13. Keys, joystick, mouse and sprites](#13-keys-joystick-mouse-and-sprites) - [14. Files in BASIC](#14-files-in-basic) |
| **XBASE** | [15. Make a table](#15-make-a-table) - [16. Find records](#16-find-records) - [17. Change and delete records](#17-change-and-delete-records) - [18. Put records in order](#18-put-records-in-order) - [19. The table on the screen: BROWSE](#19-the-table-on-the-screen-browse) - [20. Command files](#20-command-files) - [21. A program with a menu](#21-a-program-with-a-menu) |
| **Make it yours** | [22. Colors](#22-colors) - [23. The start-up script](#23-the-start-up-script) - [24. Prompt, short names and path](#24-prompt-short-names-and-path) - [25. Sound and font](#25-sound-and-font) - [26. When a change goes wrong](#26-when-a-change-goes-wrong) |
| **Look it up** | [27. What the messages mean](#27-what-the-messages-mean) - [28. All DOS commands](#28-all-dos-commands) - [29. All BASIC words](#29-all-basic-words) - [30. All XBASE commands](#30-all-xbase-commands) |

[REFERENCE.md](REFERENCE.md) has the full help text of every command.

**To start 6502DOS** on a Raspberry Pi, see
[Getting Started](https://github.com/jakebullet70/X16BareMetal/blob/main/docs/MANUAL.md) of X16BareMetal. On a Windows
PC, unzip the release and start `RUN.BAT`.

In this book, a gray box is what you type, a line at a time, with Enter after each line. The text says when a box is
something else.

# DOS

## 1. The prompt

6502DOS starts with this prompt:

```text
C:\>
```

`C:` is the X16's card, and `\` is its top folder. The prompt waits for a command. Capital and small letters are the same.

```
VER
DIR
HELP
HELP COPY
```

`VER` tells the version. `DIR` lists the files. `HELP` lists the help topics, and `HELP COPY` tells about one of them.
`COPY -?` shows the same help.

### Keys at the prompt

| Key | What it does |
|---|---|
| Up, Down | Bring back the last 8 lines. Change one, and press Enter to run it again. |
| Left, Right, Home, End | Move in the line |
| Ins | Changes between insert and overwrite |
| Del, Backspace | Delete the character at the cursor, or the one before it |
| Tab | Completes a name. Press it again for the next match, and Shift+Tab for the one before. |
| Ctrl+C | Stops a program or a script |

Tab saves the most typing. Type `LIST REA` and press Tab: the line becomes `LIST README.TXT`.

### Turn it off

```text
SHUTDOWN
```

It counts down 30 seconds. Any key stops it. `SHUTDOWN -NOW` does not count. `RESTART` starts the computer again.

## 2. Files and folders

### Look around

```
DIR
CD \source\basic
DIR
CD ..
CD \
DIR *.TXT
```

`CD` goes to a folder. `CD ..` goes to the folder above, and `CD \` to the top. In a name, `*` stands for any letters, and
`?` for one letter.

`HDIR` lists the files in columns and colors, the folders first. `H` is short for it.

![HDIR C:\sys](pics/hdir.png)

### Make a folder, and copy files

```
MD WORK
COPY README.TXT WORK
CD WORK
COPY README.TXT NOTES.TXT
COPY README.TXT "MY NOTES.TXT"
DIR
```

`MD` makes a folder. When the target of `COPY` is a folder, the copy keeps its name. A name with a space goes in quotes.

**Warning:** `COPY` replaces a file with the same name, and does not ask.

### Rename and delete

```
REN NOTES.TXT OLD.TXT
DEL OLD.TXT
CD \
```

`REN` renames a file, and `DEL` deletes it. Each takes one file and no `*`. There is no way to get a deleted file back.

**Warning:** outside the file's folder, `REN` needs the folder in both names, as in `REN WORK\A.TXT WORK\B.TXT`. Without it
in the second name, the file moves out of its folder.

To delete many files, tag them in [XT](#5-the-file-manager-xt).

### Whole folders

```
XCOPY WORK COPY1 -s
TREE COPY1 -F
DELTREE COPY1 -y
```

`XCOPY` copies the files of a folder, and `-s` takes the folders in it too. It makes the target. It asks before it replaces a
file. `TREE` draws the folders, and `-F` adds the files. `DELTREE` deletes a folder with all it holds. Without `-y` it asks
first.

`RD` removes a folder that is empty.

### Go somewhere and come back

```
PUSHD C:\sys\themes
DIR
POPD
```

`PUSHD` remembers the folder you are in, then goes to the other one. `POPD` goes back.

### Names

- A name holds up to 32 characters, with the dot and the letters after it.
- `README.TXT` and `readme.txt` are the same file. The card keeps the letters as you typed them.
- The letters after the dot tell what a file is:

| Name ends in | It is |
|---|---|
| `.COM`, `.SCOM` | A program. Type its name to start it, without the dot and what follows. |
| `.CMD` | A script. Type its name to start it. |
| `.BAS` | A BASIC program |
| `.PRG` | A command file of XBASE. A `.PRG` program for the X16's own ROM does not run in 6502DOS. |
| `.DB`, `.NDX` | A table of XBASE, and its index |
| `.TXT` | A text |

## 3. Read and search a text

```
LIST README.TXT
HEAD -n 3 README.TXT
TAIL -n 2 README.TXT
GREP -i -n help README.TXT
```

`LIST` prints a text. `HEAD` prints its first lines, and `TAIL` the last ones. `GREP` prints the lines that hold a word. `-i`
ignores capitals, and `-n` prints the line numbers.

For a long text, `VIEW` is better:

```text
VIEW C:\sys\HELP.HLP
```

The arrows, PgUp and PgDn move. `F` finds a word, and `N` finds it again. `Q` ends it.

### Send the output somewhere else

```
DIR C:\sys > LIST.TXT
PRINT "Buy milk" >> TODO.TXT
PRINT "Buy bread" >> TODO.TXT
LIST TODO.TXT
DIR C:\sys | GREP HELP
```

| Sign | What it does |
|---|---|
| `>` | Writes the output to a new file |
| `>>` | Adds the output to the end of a file |
| `<` | Reads the input from a file |
| `\|` | Gives the output to the next program |

The words `TO`, `APPEND` and `FROM` do the same as `>`, `>>` and `<`.

`DIR C:\sys | MORE` shows a long list a screen at a time.

## 4. Write a text: TED

```text
TED NOTES.TXT
```

`TED` opens the text, or starts a new one. Type as in any editor.

![TED with a new text](pics/ted.png)

| Key | What it does |
|---|---|
| Ctrl+S | Saves |
| Ctrl+Q | Ends TED. With changes that are not saved, it asks. |
| Shift and an arrow | Selects |
| Ctrl+C, Ctrl+X, Ctrl+V | Copy, cut, paste |
| Home, End, PgUp, PgDn | Move |
| F1 | Shows all the keys |
| Shift+F1 | Shows the DOS help for the word at the cursor |

A `*` before the name in the last row says that the text is not saved. A text holds up to 65,535 bytes.

You need TED for scripts, for command files of XBASE and for the start-up script.

## 5. The file manager: XT

```text
XT
```

The folders are at the left, and the files at the right. The last two rows show the keys you can press.

![XT](pics/xt.png)

| Key | What it does |
|---|---|
| Up, Down, PgUp, PgDn | Move |
| Tab | Goes to the other side |
| Enter | In the folders: opens the folder, or closes it |
| F1 | Shows the help |
| Q | Ends XT |

With a file picked:

| Key | What it does |
|---|---|
| V | Views it |
| E | Edits it with TED |
| C, M | Copies it, moves it |
| R | Renames it |
| D | Deletes it, after a question |
| T, U | Tags it, untags it |

**To work on many files at once,** tag each one with T. Then hold Ctrl: Ctrl+C copies the tagged files, Ctrl+O moves them, and
Ctrl+D deletes them. Ctrl+T tags every file of the folder.

**To find a file,** press Ctrl+F, type a name such as `*.TXT`, and press Enter. XT looks through the whole card.

When XT asks for a folder, F2 lets you pick it in the tree. Alt+Q ends XT and leaves you in the folder you picked.

## 6. Zip files and backups

```
ZIP WORK WORK\*.TXT
UNZIP -l WORK
MD OUT
UNZIP -d OUT WORK
```

`ZIP` puts files in one file, `WORK.ZIP`, and makes them smaller. `UNZIP -l` lists what is in it, and `UNZIP` takes the files
out. `-d OUT` puts them in the folder `OUT`.

`ZIP -r BACKUP WORK` takes a whole folder, with the folders in it. A PC opens the zip too.

Keep a copy of your files on another card or PC. On the Raspberry Pi, all of the X16's files are in `6502DOS.IMG`, so copy that
one file.

## 7. The clock, the card and the network

### The clock

```
DATE 2026-12-30
TIME 18:30
DATE
TIME
```

The date is the year, the month and the day. The files that you save get this date.

### The computer and the card

```
SI
MEM
DISKFREE
CHKDSK
```

| Command | What it tells |
|---|---|
| `SI` | The CPU and its speed, the versions, the memory, the card and the clock |
| `MEM` | The free memory |
| `DISKFREE` | The free space on the card |
| `CHKDSK` | Whether the card has errors. It changes nothing. |

### The network

```
NETSTAT
NETTIME
```

`NETSTAT` tells whether the X16 has a network, and its address. `NETTIME` sets the clock from the network. Both need a network
card. On a Raspberry Pi, `network=on` in `x16bm.txt` gives the X16 one. Without a card, `NETSTAT` prints
`No network: no network card`.

## 8. Scripts

A script is a text with commands, a line each. Its name ends in `.CMD`. Type its name to run it.

### The first one

Type `TED HELLO.CMD`, write this line, save with Ctrl+S and end with Ctrl+Q. This is the file `HELLO.CMD`:

```bat
PRINT "Hello, " + P1$
```

Run it:

```
HELLO World
```

It prints `Hello, World`. `P1$` is the first word after the name, `P2$` the second, up to `P9$`.

### Ask, and decide

This is the file `PICK.CMD`:

```bat
PRINT "1  Show the files"
PRINT "2  Show the date"
INPUT N
IF N = 1 GOTO showfiles
IF N = 2 GOTO showdate
PRINT "No such pick"
EXIT

showfiles:
DIR
EXIT

showdate:
DATE
```

```
PICK
```

`INPUT` waits for a number. `IF` runs the rest of its line when the test is true. `GOTO` goes to a label, a name with a colon
on a line of its own. `EXIT` ends the script.

### Repeat

This is the file `COUNT.CMD`:

```bat
N = 1
REPEAT 5
  PRINT N; " ";
  N = N + 1
ENDREP
PRINT ""
```

```
COUNT
```

It prints `1 2 3 4 5`. A `;` at the end of `PRINT` stays on the line.

### A useful one: a backup

This is the file `BACKUP.CMD`:

```bat
IF P1$ = ""
  PRINT "Use: BACKUP folder"
  EXIT
ENDIF
F$ = P1$
EXIST F$
IF P1$ = "0"
  PRINT "No folder " + F$
  EXIT
ENDIF
T$ = "C:\BACKUP\" + F$
XCOPY F$ T$ -s -y
PRINT F$ + " is in " + T$
```

```
BACKUP WORK
BACKUP
BACKUP NOTHERE
```

The first one copies the folder `WORK` to `C:\BACKUP\WORK`. The other two print what is wrong.

**Warning:** each program that a script runs empties `P1$` to `P9$`, and many put a result there. `EXIST` puts `1` or `0` in
`P1$`. So copy `P1$` to a name of your own first, as `F$ = P1$` does.

### What a script can use

| Word | What it is |
|---|---|
| `A` to `Z` | Whole numbers, from -32768 to 32767 |
| `A$` to `Z$` | Texts, up to 255 characters |
| `P1$` to `P9$` | The words after the script's name, or the results of a program |
| `CURDIR$` | The folder you are in |
| `ERRORLEVEL` | The number that the last program ended with. 0 is good. |
| `CALL NAME` | Runs another script, and comes back |
| `GOSUB label`, `RETURN` | Runs a part of the script, and comes back |
| `ONERROR 1` | Goes on after an error. Without it, an error ends the script. |
| `WAIT 2`, `PAUSE` | Waits 2 seconds, or for a key |
| `REM`, `'` | A comment |

`SILENT` after a program's name hides its output and keeps the result. This is the file `TODAY.CMD`:

```bat
DATE SILENT
D$ = P2$ + " " + P1$
DISKFREE SILENT
PRINT D$ + ", " + P1$ + " KB free"
```

```
TODAY
```

`HELP DATE` tells what each of `P1$` to `P5$` holds after `DATE`. Each program of this kind has such a list.

# BASIC

## 9. Your first program

```
DOSBASIC
PRINT 6*7
PRINT "Hello"
```

`DOSBASIC` starts Microsoft BASIC. A line without a number runs at once. A line with a number becomes a part of the program:

```
10 PRINT "One"
20 PRINT "Two"
15 PRINT "One and a half"
LIST
RUN
```

`LIST` shows the program in the order of the numbers, and `RUN` runs it. The steps of 10 leave room for lines in between.

- To change a line, type it again with the same number.
- To delete a line, type only its number.

```
15
10 PRINT "The first"
LIST
```

### Save and load

```
SAVE "FIRST.BAS"
NEW
LOAD "FIRST.BAS"
LIST
FILES "*.BAS"
```

`SAVE` replaces a file with the same name, and does not ask. `NEW` clears the program from memory. `LOAD` brings it back.

`QUIT` goes back to DOS. There, `DOSBASIC FIRST.BAS` starts BASIC and runs the program.

You can write a program with TED too. BASIC does not keep the spaces at the start of a line, and TED does.

Ctrl+C stops a program that runs. `CONT` goes on.

## 10. The language

`HELP` in BASIC lists the words, and `HELP PRINT` tells about one.

### Numbers and texts

```
NEW
A=7: B=2
PRINT A/B, A MOD B, INT(A/B)
N$="COMMANDER"
PRINT LEFT$(N$,3);LEN(N$);MID$(N$,4,3)
```

A name with a `$` holds a text. A `:` puts two statements on a line. `;` in `PRINT` joins, and `,` goes to the next column. Only the
first two letters of a name count, so `APPLES` and `APRIL` are the same variable.

### Ask and decide

```
NEW
10 INPUT "Your name";N$
20 INPUT "Your age";A
30 IF A>=18 THEN
40   PRINT N$;" is grown up."
50 ELSE
60   PRINT N$;" has";18-A;"years to go."
70 END IF
RUN
```

### Repeat

```
NEW
10 FOR I=1 TO 3: PRINT I;: NEXT
20 FOR I=10 TO 0 STEP -5: PRINT I;: NEXT
30 PRINT
40 N=1
50 DO
60   N=N*2
70   IF N>100 THEN EXIT
80 LOOP
90 PRINT N
RUN
```

`FOR` counts. `DO` and `LOOP` repeat until `EXIT`.

### Parts with a name, and lists

```
NEW
10 GOSUB TITLE
20 FOR I=1 TO 3: READ T$,P: PRINT T$;TAB(12);P: NEXT
30 END
40 TITLE: PRINT RPT$("-",20): RETURN
50 DATA "Apples",3,"Pears",5,"Plums",2
RUN
```

`TITLE:` is a label. `GOSUB` goes there, and `RETURN` comes back. `READ` takes the values of `DATA`, one after the other.

An array holds many values under one name:

```
NEW
10 DIM S(3)
20 FOR I=1 TO 3: S(I)=I*I: NEXT
30 FOR I=3 TO 1 STEP -1: PRINT S(I);: NEXT
40 PRINT
RUN
```

## 11. A game

```
NEW
10 PRINT "I have a number from 1 to 100."
20 PRINT "Press a key to start."
30 DO: R=RND(1): GET K$: IF K$<>"" THEN EXIT
40 LOOP
50 N=INT(RND(1)*100)+1: T=0
60 DO
70   INPUT "Your guess";G: T=T+1
80   IF G=N THEN EXIT
90   IF G<N THEN PRINT "Too low"
100  IF G>N THEN PRINT "Too high"
110 LOOP
120 PRINT "Right, in";T;"guesses!"
SAVE "GUESS.BAS"
RUN
```

`RND(1)` gives a number from 0 to below 1. After each start of BASIC it gives the same numbers again. Line 30 takes numbers until
you press a key, so each game is different.

**To change it:** use 1000 in place of 100 in lines 10 and 50, or end the game after 7 guesses with
`105 IF T=7 THEN PRINT "No more guesses. It was";N: END`.

## 12. Draw

```
NEW
10 COLOR 1,0: SCREEN 2
20 RECT 20,20,120,90,6
30 FRAME 20,20,120,90,1
40 CIRCLE 220,60,40,7
50 LINE 0,120,319,120,5
60 CHAR 100,140,"HELLO X16",14
70 GET K$: IF K$="" THEN 70
80 SCREEN 0
RUN
```

![The picture of this program](pics/shapes.png)

`SCREEN 2` has 320 by 240 points in 16 colors. Point 0,0 is at the top left. Line 70 waits for a key, and `SCREEN 0` goes back to
the text.

| Statement | Draws |
|---|---|
| `PSET x,y,c` | A point |
| `LINE x1,y1,x2,y2,c` | A line |
| `FRAME x1,y1,x2,y2,c` | The edge of a box |
| `RECT x1,y1,x2,y2,c` | A full box |
| `CIRCLE x,y,r,c` | A circle |
| `CHAR x,y,a$,c` | A text |

`c` is the color:

| | | | |
|---|---|---|---|
| 0 black | 4 purple | 8 orange | 12 gray |
| 1 white | 5 green | 9 brown | 13 light green |
| 2 red | 6 blue | 10 light red | 14 light blue |
| 3 cyan | 7 yellow | 11 dark gray | 15 light gray |

**Warning:** these statements do not check the numbers. Keep each point on the screen.

`DOSBASIC C:\source\basic\GFXDEMO.bas` at the DOS prompt shows more.

## 13. Keys, joystick, mouse and sprites

### Move a ball

A sprite is a small picture that moves over the screen. This program moves one with the arrow keys or a joystick:

```
NEW
10 SCREEN 0: PRINT "The arrows move the ball. Esc ends."
20 VMEMSET $14000,$77,32
30 X=300: Y=100
40 SPRITE 1 SHAPE $A00 LOWCOL XYSIZE 8,8 AT X,Y ON
50 DO
60 PAUSE 0
70 K=KEYHELD(0): J=JOY(1): IF J>0 THEN K=K OR (J AND 15)
80 IF (K AND 1) AND X<630 THEN X=X+2
90 IF (K AND 2) AND X>1 THEN X=X-2
100 IF (K AND 4) AND Y<232 THEN Y=Y+1
110 IF (K AND 8) AND Y>0 THEN Y=Y-1
120 IF K AND 64 THEN EXIT
130 SPRITE 1 AT X,Y
140 LOOP
150 SPRITE 1 OFF
160 GET K$: IF K$<>"" THEN 160
SAVE "BALL.BAS"
RUN
```

| Line | What it does |
|---|---|
| 20 | Fills the picture with color 7, yellow, in the video memory at `$14000` |
| 40 | Shows sprite 1 with that picture. `SHAPE` is the address divided by 32. |
| 60 | Waits for the next picture of the screen, so the ball moves evenly |
| 70 | Reads the keys and the first joystick. `JOY(1)` is -1 without one. |
| 80 to 110 | Move the ball: 1 is right, 2 left, 4 down and 8 up |
| 160 | Takes the keys that wait, so that the prompt does not get them |

`HELP KEYHELD` and `HELP JOY` list all the keys and buttons.

### Draw with the mouse

```
NEW
10 SCREEN 2: MOUSE 1
20 IF MOUSE(0)<0 THEN SCREEN 0: PRINT "No mouse": END
30 DO
40 IF MOUSE(2) AND 1 THEN PSET MOUSE(0),MOUSE(1),14
50 IF KEYHELD(0) AND 64 THEN EXIT
60 LOOP
70 MOUSE 0: SCREEN 0
RUN
```

Hold the left button to draw. Esc ends it. `MOUSE(0)` and `MOUSE(1)` are the place, and `MOUSE(2)` is the buttons.

## 14. Files in BASIC

This program writes a file, then reads it back:

```
NEW
10 OPEN 1,"SCORES.TXT",1
20 PRINT# 1,"Ann,120"
30 PRINT# 1,"Bob,95"
40 CLOSE 1
50 OPEN 1,"SCORES.TXT"
60 DO
70   INPUT# 1,N$,S
80   PRINT N$;S
90   IF ST AND 64 THEN EXIT
100 LOOP
110 CLOSE 1
RUN
```

`OPEN 1,name,1` writes a new file, `OPEN 1,name,2` adds to its end, and `OPEN 1,name` reads it. The first 1 is a number of your
own for the file. `ST AND 64` is true at the end of the file.

```
QUIT
```

# XBASE

## 15. Make a table

XBASE keeps tables: people, records, parts, anything that is a list. Its prompt is a dot.

```
XBASE
CREATE PEOPLE
```

`CREATE` asks for the fields, one after the other. Type a name, a type and a length for each, and an empty line at the end:

```
NAME,C,20
CITY,C,15
AGE,N,3

```

| Type | Holds |
|---|---|
| `C` | Text, up to 255 characters |
| `N` | A number, up to 10 long. `PRICE,N,8,2` has 2 places after the point. |
| `L` | Yes or no. Type `PAID,L`. |
| `D` | A date. Type `BORN,D`. |

### Add records

```
APPEND
Bob Jones
Denver
17
Ann Smith
Boston
34
Carl Young
Boston
52

LIST
```

`APPEND` asks for each field. An empty answer to the first field ends it. `LIST` shows the table:

```text
    1  Bob Jones            Denver           17
    2  Ann Smith            Boston           34
    3  Carl Young           Boston           52
```

Each change is on the card at once. There is no save command.

`QUIT` ends XBASE. The next time, `USE PEOPLE` opens the table. `HELP` lists the topics, and `HELP APPEND` tells about one.

## 16. Find records

```
LIST FOR AGE > 30
LIST FOR CITY = "Boston"
LIST FOR CITY = "Boston" .AND. AGE < 40
LIST FOR UPPER(CITY) = "BOS"
COUNT FOR AGE > 30
SUM AGE
```

`FOR` picks the records. The signs are `=`, `<`, `>`, `<=`, `>=` and `<>` or `#` for "not equal". `.AND.`, `.OR.` and `.NOT.` have a dot on each
side.

Capital and small letters are different in a text, so `CITY = "boston"` finds none. `UPPER()` makes capitals first. The texts compare
over the length of the right one, so `"BOS"` finds `Boston`.

### One record at a time

XBASE always has a current record.

```
GO 2
DISPLAY
? NAME, AGE * 2
LOCATE FOR AGE > 50
DISPLAY
```

`GO 2` goes to record 2, and `DISPLAY` shows it. `?` prints a value. `LOCATE` goes to the first record that fits, and `CONTINUE` to
the next one.

### Hide the rest

```
SET FILTER TO CITY = "Boston"
LIST
SET FILTER TO
```

Until the filter goes, each command sees only the people of Boston.

## 17. Change and delete records

```
GO 1
REPLACE AGE WITH 18
REPLACE ALL CITY WITH "Chicago" FOR CITY = "Denver"
LIST
```

Without `ALL` or `FOR`, `REPLACE` changes the current record only. `EDIT` asks for each field of the current record, and an empty
answer keeps the old value.

```
GO 2
DELETE
LIST
RECALL ALL
```

`DELETE` only marks the record. `LIST` shows the mark as a `*` after the number. `RECALL ALL` takes all the marks away. `PACK`
removes the marked records for good.

**Warning:** after `LIST` or `REPLACE ALL`, no record is current, and `DELETE` then prints `0 records deleted`. Use `GO` first.

**Warning:** `ZAP` removes every record, and does not ask.

## 18. Put records in order

```
INDEX ON NAME TO NAMES
LIST
FIND Carl
DISPLAY
```

`INDEX` makes the file `NAMES.NDX`, and the table now shows in the order of the names. `FIND` jumps to a name, also in a large
table. It takes the first letters of the name.

`INDEX ON CITY + NAME TO CITIES` sorts by city, and by name in each city.

The next time, open the table with its index:

```
USE PEOPLE INDEX NAMES
LIST
```

**Warning:** records that you add or change without the index do not get into it. Then open the table with the index, and type
`REINDEX`.

## 19. The table on the screen: BROWSE

```text
BROWSE
```

![BROWSE](pics/browse.png)

| Key | What it does |
|---|---|
| Up, Down, PgUp, PgDn | Move through the records |
| Left, Right, Tab | Move through the fields |
| Ctrl+Enter | Changes the field. Enter keeps the new value, and Esc the old one. |
| Ctrl+U | Marks the record as deleted, or takes the mark away |
| Esc | Ends BROWSE |

You can pick the fields, and give them a width and a name:

```text
BROWSE FIELDS NAME:12 "Who", AGE
```

### Change the fields of a table

To add a field to a table that has records, close it first:

```text
CLOSE
MODSTRU PEOPLE
```

Ins adds a field, Enter changes one, and Del removes one. Ctrl+W saves, and Esc quits. The old table stays as `PEOPLE.BAK`. When
the table has an index, open both and type `REINDEX`.

## 20. Command files

A command file is a text with XBASE commands, a line each. Its name ends in `.PRG`. `MODIFY COMMAND REPORT` at the dot opens
`REPORT.PRG` in TED. `TED REPORT.PRG` at the DOS prompt does the same.

This is the file `REPORT.PRG`:

```foxpro
* The people older than 30, in the order of their names
USE PEOPLE INDEX NAMES
? "Older than 30, on " + DATE()
LIST FOR AGE > 30
SUM AGE FOR AGE > 30 TO TOTAL
COUNT FOR AGE > 30 TO N
? "Mean age:", TOTAL / N
CLOSE
```

Run it at the dot:

```
DO REPORT
```

| Line | What it does |
|---|---|
| `* text` | A comment |
| `N = 5` | Keeps a value under a name |
| `ACCEPT "Name? " TO WHO` | Asks for a text. `INPUT` asks for a number. |
| `IF`, `ELSE`, `ENDIF` | Decide |
| `DO WHILE`, `ENDDO` | Repeat |
| `DO CASE`, `CASE`, `OTHERWISE`, `ENDCASE` | Run the lines of the first `CASE` that is true |
| `DO NAME` | Runs another command file, or the `PROCEDURE` of that name in this one |
| `DO NAME WITH 5, "Ann"` | Runs it with values. `PARAMETERS N, WHO` as its first line names them. |
| `RETURN` | Ends this one |

An error stops the file, and shows the line and its number.

At the DOS prompt, `XBASE REPORT` starts XBASE with the command file. With `QUIT` as the last line of the file,
`XBASE REPORT > OUT.TXT` writes the report to a text.

## 21. A program with a menu

This address book puts all of it together. Make the table first:

```
CREATE PHONES
NAME,C,20
PHONE,C,14

```

This is the file `ADDRESS.PRG`:

```foxpro
USE PHONES
DO WHILE .T.
  CLEAR
  @ 1, 10 SAY "Address book"
  @ 3, 10 PROMPT "Add"
  @ 4, 10 PROMPT "List"
  @ 5, 10 PROMPT "Quit"
  MENU TO PICK
  IF PICK = 1
    APPEND BLANK
    @ 8, 10 SAY "Name " GET NAME
    @ 9, 10 SAY "Phone" GET PHONE PICTURE "(999) 999-9999"
    READ
  ENDIF
  IF PICK = 2
    CLEAR
    LIST
    WAIT
  ENDIF
  IF PICK = 3 .OR. PICK = 0
    CLEAR
    CLOSE
    RETURN
  ENDIF
ENDDO
```

```
DO ADDRESS
```

Pick with the arrows and Enter, or press the first letter.

| Line | What it does |
|---|---|
| `@ 1, 10 SAY` | Prints at row 1, column 10. Both count from 0. |
| `@ 3, 10 PROMPT`, `MENU TO PICK` | Make a menu, and put the number of the pick in `PICK`. Esc gives 0. |
| `APPEND BLANK` | Adds an empty record |
| `GET`, `READ` | Show the fields, and let you type in them |
| `PICTURE` | A `9` takes a digit. The other signs stay as they are. |
| `WAIT` | Waits for a key |

**To change it:** add `@ 6, 10 PROMPT "Find"` after the other prompts, and these lines before the last `IF`:

```text
  IF PICK = 4
    CLEAR
    ACCEPT "Name? " TO WHO
    LIST FOR NAME = WHO
    WAIT
  ENDIF
```

`C:\source\xbase\bugs` on the card has a larger sample. To try it, type `CD \source\xbase\bugs` at the DOS prompt, then
`XBASE MMENU`. Pick there with the arrows and Enter.

```
QUIT
```

# Make it yours

## 22. Colors

### Pick a theme

```
REG THEME = LIGHT
CONCOLOR
CLS
```

The themes are `DARK`, `LIGHT` and `GRAY`. `REG` keeps your pick, and `CONCOLOR` shows it. `TED`, `VIEW` and `XT` use the same theme.

The card has three more in `C:\Utils`. Copy one to the themes, then pick it:

```
COPY C:\Utils\CUSTOM-DARK.GTH C:\sys\themes\NIGHT.GTH
REG THEME = NIGHT
CONCOLOR
```

### Make a theme

```text
THEMED BLUE
```

![THEMED](pics/themed.png)

1. Pick a part with Up and Down. "Console" is the color of the prompt.
2. Change its color with Left and Right. Tab goes from the background to the text and back.
3. The left side shows how it looks.
4. Press `S` and Enter to save, and Esc to end.

Then use it:

```text
REG THEME = BLUE
CONCOLOR
```

## 23. The start-up script

`C:\startup.cmd` is a script that runs each time 6502DOS starts. Make a copy, then change it:

```
CD \
COPY startup.cmd startup.old
```

```text
TED C:\startup.cmd
```

Put your lines at the end. Some to try:

| Line | What it does |
|---|---|
| `VOL SILENT` | Brings back the volume that you set with `VOL` |
| `BIND LS = DIR` | Makes a short name |
| `LIST C:\TODO.TXT` | Shows your list of things to do |
| `NETTIME` | Sets the clock from the network |
| `XT` | Starts the file manager, or any program. Put it last. |
| `DOSBASIC C:\GUESS.BAS` | Starts a BASIC program |

`RUN C:\sys\ROMSHELL.COM` runs the start-up script at once, so you see your change without a restart. `EXIT` comes back.

## 24. Prompt, short names and path

These last until the next start. To keep one, put its line in `C:\startup.cmd`.

### The prompt

```
PROMPT$ = "$N$G "
PROMPT$ = "[$P] "
PROMPT$ = "$P$G"
```

| Sign | Shows |
|---|---|
| `$P` | The drive and the folder |
| `$N` | The drive |
| `$G`, `$L`, `$B`, `$Q` | `>`, `<`, `\|`, `=` |
| `$_` | A new line |

### Short names

```
BIND LS = DIR
LS *.TXT
BIND E = TED
BIND
BIND LS =
```

`BIND` alone lists them. An empty one removes the name. `H` for `HDIR` and `SET` for `SETSYS` are there from the start-up script.

### Where DOS looks for a program

```
PATH$ = "C:\sys;C:\;C:\apps"
SETSYS
WHERE TED
```

A script or a program in one of these folders starts from every folder. `C:\apps` is empty and there for your own. `SETSYS` shows
the settings, and `WHERE` tells which program a name starts.

### A drive letter for a folder

```
SUBST E: C:\source\basic
DIR E:
SUBST E: -d
```

## 25. Sound and font

```
VOL 20
VOL
BEEP
FONT C:\sys\themes\CP437.F08
```

`VOL` sets the volume of the beep, from 0 to 63. `FONT` loads letters of another shape, until the next start. `FONTEDIT` in
`C:\source\sysbas\FONTEDIT` makes fonts of your own, and is still in test.

## 26. When a change goes wrong

When a bad line in `C:\startup.cmd` keeps 6502DOS from starting, turn the computer off and on. While the screen shows
`F5 Skip STARTUP.CMD`, press a key:

| Key | What it does |
|---|---|
| F5 | Starts without the start-up script |
| F8 | Asks before each line of it. `N` skips the line. |

There are 2 seconds for it. On a Raspberry Pi this comes after the countdown of the Pi. After F5, the path is not set. Type it, and
bring back your copy:

```
PATH$ = "C:\sys;C:\"
COPY C:\startup.old C:\startup.cmd
```

| What went wrong | What to do |
|---|---|
| The text has the color of the background | `REG THEME = DARK`, then `CONCOLOR` |
| The prompt is odd | `PROMPT$ = "$P$G"` |
| `Bad command or file name` for every program | `PATH$ = "C:\sys;C:\"` |
| The letters are wrong | Start the computer again. The font goes back. |

# Look it up

## 27. What the messages mean

| Message | What it means |
|---|---|
| `Bad command or file name` | No command, script or program has this name. Check it, and check the path with `SETSYS`. |
| `File not found` | No file has this name in this folder. `DEL` says it for a folder and for a name with `*` too. |
| `Path not found` | A folder in the name is not there, or a name has more than 32 characters. |
| `Access denied` | The folder is not empty, the name is there already, or the file is read-only. |
| `Target must be a directory` | `COPY` with `*` needs a folder as its target. |
| `File cannot be copied onto itself` | The source and the target are the same file. |
| `Attempt to remove the current directory` | Leave the folder with `CD ..`, then remove it. |
| `Insufficient disk space` | The card is full. |
| `Insufficient memory` | The program does not fit in the memory. In a script: a script that `CALL` started cannot use `CALL`. |
| `Drive not ready` | The card cannot be read. |
| `Syntax error`, `Type mismatch` | A line is typed wrong, or mixes a text and a number. `NAME -?` shows how a command goes. |
| `Label not found` | A `GOTO` or `GOSUB` names a label that is not in the script. |
| `?SYNTAX ERROR IN 40` | In BASIC: line 40 is typed wrong. `LIST 40` shows it. |
| `No table in use` | In XBASE: open a table with `USE` first. |
| `Record out of range` | In XBASE: no record is current. Use `GO` first. |
| `Variable not found` | In XBASE: no field and no variable has this name. `DISPLAY STRUCTURE` lists the fields. |

## 28. All DOS commands

`HELP NAME` and [REFERENCE.md](REFERENCE.md) have each one in full.

**Files and folders**

| Command | What it does |
|---|---|
| `DIR`, `FILES` | List the files |
| `HDIR` | Lists them in columns and colors |
| `CD`, `CHDIR` | Go to a folder |
| `MD`, `MKDIR` | Make a folder |
| `RD`, `RMDIR` | Remove an empty folder |
| `COPY` | Copies files |
| `REN`, `RENAME` | Rename a file |
| `DEL`, `DELETE` | Delete a file |
| `XCOPY` | Copies a folder |
| `DELTREE` | Deletes a folder and all it holds |
| `TREE` | Draws the folders |
| `PUSHD`, `POPD` | Go to a folder and come back |
| `SUBST` | Makes a drive letter for a folder |
| `ZIP`, `UNZIP` | Pack and unpack zip files |
| `WHERE` | Tells which program a name starts |
| `XT` | The file manager |

**Texts**

| Command | What it does |
|---|---|
| `LIST`, `TYPE` | Print a text |
| `VIEW` | Shows a text page by page, and finds words |
| `BMXVIEW` | Shows BMX pictures |
| `MORE` | Shows the output a screen at a time |
| `HEAD`, `TAIL` | Print the first or the last lines |
| `GREP` | Prints the lines that match |
| `TED` | The text editor |
| `EDIT` | An editor with menus, in `C:\source\sysbas\EDIT`, still in test |
| `HELPED` | Edits a small text in a form |

**The system**

| Command | What it does |
|---|---|
| `HELP` | Shows the help |
| `VER`, `VERSION` | Tell the version |
| `DATE`, `TIME` | Tell or set the clock |
| `UPTIME` | Tells the time since the start |
| `SI` | Tells what is in the computer |
| `MEM` | Tells the free memory |
| `DISKFREE`, `DISKINFO` | Tell the space on the card |
| `CHKDSK` | Checks the card |
| `NETSTAT`, `NETTIME` | Tell the state of the network, and set the clock from it |
| `SHUTDOWN`, `RESTART` | Turn off, start again |

**Your settings**

| Command | What it does |
|---|---|
| `REG` | Reads and sets a setting |
| `CONCOLOR` | Shows the color of the theme |
| `COLOR` | Sets the color of the text. `HELP COLORS` lists the names. |
| `THEMED` | Makes a theme |
| `FONT`, `FONTEDIT` | Load a font, make a font |
| `VOL`, `BEEP` | Set the volume, beep |
| `BIND` | Makes a short name |
| `SETSYS` | Sets the prompt and the path |

**Scripts**

| Command | What it does |
|---|---|
| `PRINT`, `INPUT` | Print, ask |
| `IF`, `ENDIF` | Decide |
| `REPEAT`, `ENDREP` | Repeat |
| `GOTO`, `GOSUB`, `RETURN` | Go to a label, and come back |
| `CALL`, `RUN` | Run a script and come back, or run it and end this one |
| `EXIST` | Tells whether a file is there |
| `ONERROR` | Goes on after an error, or not |
| `WAIT`, `PAUSE` | Wait some seconds, or for a key |
| `CLS`, `LOCATE` | Clear the screen, move the cursor |
| `EXIT` | Ends the script or the shell |
| `REM` | A comment |

**Languages and demos**

| Command | What it does |
|---|---|
| `DOSBASIC`, `HELPBAS` | Microsoft BASIC, and its help |
| `XBASE`, `HELPXBASE` | The database, and its help |
| `HELPSYSBAS` | The help of SysBAS, the compiler that 6502DOS is written with. The compiler runs on a PC. |
| `SPRITEEDIT` | Draws sprites |
| `SPRDEMO`, `GUIDEMO` | Demos of sprites, and of forms and menus |
| `ROMSHELL`, `CMDSHELL` | Start a second shell |

## 29. All BASIC words

`HELP NAME` in BASIC, `HELPBAS NAME` in DOS and [REFERENCE.md](REFERENCE.md) have each one in full.

| For | Words |
|---|---|
| The program | `RUN` `LIST` `NEW` `CONT` `CLEAR` `STOP` `END` `REM` `CHAIN` `COMMAND$` `QUIT` `HELP` |
| Files | `LOAD` `SAVE` `FILES` `NAME` `KILL` `OPEN` `CLOSE` `PRINT#` `INPUT#` `GET` `CMD` `ST` |
| Text on the screen | `PRINT` `TAB` `POS` `CLS` `LOCATE` `COLOR` `TEXTAT` |
| Keys, joystick, mouse | `INPUT` `GET` `KEYHELD` `JOY` `MOUSE` |
| Decide and repeat | `IF` `THEN` `ELSE` `FOR` `TO` `STEP` `NEXT` `DO` `LOOP` `EXIT` `CONTINUE` `GOTO` `GOSUB` `RETURN` `ON` `LABELS` |
| Values | `DIM` `DATA` `READ` `RESTORE` `DEF` `FN` |
| Numbers | `ABS` `INT` `SGN` `SQR` `RND` `MOD` `EXP` `LOG` `SIN` `COS` `TAN` `ATN` `PI` `VAL` `HEX$` `BIN$` |
| Bits | `AND` `OR` `XOR` `NOT` `SHL` `SHR` |
| Texts | `LEFT$` `RIGHT$` `MID$` `LEN` `INSTR` `CHR$` `ASC` `STR$` `UCASE$` `LCASE$` `RPT$` |
| Pictures | `SCREEN` `PALETTE` `PSET` `POINT` `LINE` `FRAME` `RECT` `CIRCLE` `CHAR` |
| Sprites | `SPRITE` `SPRITEHIT` |
| Sound | `SOUND` |
| Memory | `PEEK` `POKE` `DEEK` `DOKE` `SYS` `FRE` `VPEEK` `VPOKE` `VLOAD` `VMEMSET` `MEMCPYMV` `MEMCPYVM` |
| Time | `PAUSE` `WAIT` |

## 30. All XBASE commands

`HELP NAME` at the dot, `HELPXBASE NAME` in DOS and [REFERENCE.md](REFERENCE.md) have each one in full.

| For | Commands |
|---|---|
| Tables | `CREATE` `USE` `CLOSE` `COPY` `SELECT` `MODSTRU` `APPFROM` |
| Show | `LIST` `DISPLAY` `BROWSE` `?` `COUNT` `SUM` |
| Move | `GO` `GOTO` `SKIP` `LOCATE` `CONTINUE` `FIND` `PUSH` `POP` |
| Change | `APPEND` `EDIT` `REPLACE` `DELETE` `RECALL` `PACK` `ZAP` |
| Order | `INDEX` `REINDEX` |
| Settings | `SET` with `FILTER`, `DELETED`, `FIELDS`, `VALID`, `INDEX`, `PATH` or `REVERSE`; `REG` |
| Values | `STORE` `ACCEPT` `INPUT` `RELEASE` |
| Forms and menus | `@` `SAY` `GET` `READ` `PICTURE` `PROMPT` `MENU` `BOX` `CLEAR` `CLS` `SAVE` `RESTORE` `ON` |
| Command files | `DO` `IF` `ELSE` `ENDIF` `ENDDO` `DOCASE` `CASE` `OTHERWISE` `ENDCASE` `PROC` `PROCEDURE` `PARAMETERS` `ENDPROC` `GOSUB` `RETURN` `CANCEL` `WAIT` `MODIFY` |
| Out of XBASE | `QUIT` `EXIT` `!` `RUN` `SHELL` `HELP` |

The functions are `RECNO()` `EOF()` `BOF()` `DELETED()` `DATE()` `LASTKEY()` `LEN()` `UPPER()` `TRIM()` `VAL()` `INT()` `FILE()` `REG()`
`STR()` `SUBSTR()` `CENTER()` `INSTR()` `INLIST()` `POPUP()` `MENU()` `RECCOUNT()` `FOUND()` `TIME()` `INKEY()` `LOWER()` `LTRIM()` `LEFT()`
`RIGHT()` `SPACE()` `REPLICATE()` `CHR()` `ASC()` `AT()` `ABS()` `MOD()` `ROUND()` `IIF()` `COLORFG()` and `COLORBG()`.
`COLORFG(7)` on a line of its own prints in yellow from then on, and `COLORBG(6)` sets a blue background. `HELP COLORFG` lists the colors.
