# 6502DOS: Reference

The help text of every command. [GUIDE.md](GUIDE.md) shows how to use them, step by step.

`tools/mkref.py` makes this file from the help files on the card. Change those, not this file.

**DOS:** [`HELP`](#dos-help) [`EXIST`](#dos-exist) [`DISKFREE`](#dos-diskfree) [`DISKINFO`](#dos-diskinfo) [`DATE`](#dos-date) [`TIME`](#dos-time) [`UPTIME`](#dos-uptime) [`MEM`](#dos-mem) [`NETSTAT`](#dos-netstat) [`NETTIME`](#dos-nettime) [`SI`](#dos-si) [`CONCOLOR`](#dos-concolor) [`WHERE`](#dos-where) [`REG`](#dos-reg) [`VOL`](#dos-vol) [`SHELL`](#dos-shell) [`ROMSHELL`](#dos-romshell) [`CMDSHELL`](#dos-cmdshell) [`SCRIPTS`](#dos-scripts) [`VARIABLES`](#dos-variables) [`EXPRESSIONS`](#dos-expressions) [`PRINT`](#dos-print) [`INPUT`](#dos-input) [`IF`](#dos-if) [`ENDIF`](#dos-endif) [`REPEAT`](#dos-repeat) [`ENDREP`](#dos-endrep) [`GOTO`](#dos-goto) [`GOSUB`](#dos-gosub) [`RETURN`](#dos-return) [`ONERROR`](#dos-onerror) [`EXIT`](#dos-exit) [`REM`](#dos-rem) [`RUN`](#dos-run) [`CALL`](#dos-call) [`FILES`](#dos-files) [`DIR`](#dos-dir) [`LIST`](#dos-list) [`TYPE`](#dos-type) [`COPY`](#dos-copy) [`CHDIR`](#dos-chdir) [`CD`](#dos-cd) [`DELETE`](#dos-delete) [`DEL`](#dos-del) [`MKDIR`](#dos-mkdir) [`MD`](#dos-md) [`RMDIR`](#dos-rmdir) [`RD`](#dos-rd) [`RENAME`](#dos-rename) [`REN`](#dos-ren) [`VERSION`](#dos-version) [`VER`](#dos-ver) [`SETSYS`](#dos-setsys) [`BIND`](#dos-bind) [`COLOR`](#dos-color) [`COLORS`](#dos-colors) [`CLS`](#dos-cls) [`BEEP`](#dos-beep) [`LOCATE`](#dos-locate) [`WAIT`](#dos-wait) [`PAUSE`](#dos-pause) [`PROMPT`](#dos-prompt) [`REDIRECT`](#dos-redirect) [`TO`](#dos-to) [`APPEND`](#dos-append) [`FROM`](#dos-from) [`VIEW`](#dos-view) [`BMXVIEW`](#dos-bmxview) [`EDIT`](#dos-edit) [`TED`](#dos-ted) [`XT`](#dos-xt) [`TREE`](#dos-tree) [`MORE`](#dos-more) [`HEAD`](#dos-head) [`TAIL`](#dos-tail) [`GREP`](#dos-grep) [`XCOPY`](#dos-xcopy) [`DELTREE`](#dos-deltree) [`SUBST`](#dos-subst) [`CHKDSK`](#dos-chkdsk) [`DOSBASIC`](#dos-dosbasic) [`XBASE`](#dos-xbase) [`HELPBAS`](#dos-helpbas) [`HELPXBASE`](#dos-helpxbase) [`HELPSYSBAS`](#dos-helpsysbas) [`HDIR`](#dos-hdir) [`HELPED`](#dos-helped) [`THEMED`](#dos-themed) [`FONT`](#dos-font) [`FONTEDIT`](#dos-fontedit) [`SPRITEEDIT`](#dos-spriteedit) [`SPRDEMO`](#dos-sprdemo) [`GUIDEMO`](#dos-guidemo) [`ZIP`](#dos-zip) [`UNZIP`](#dos-unzip) [`PUSHD`](#dos-pushd) [`POPD`](#dos-popd) [`SHUTDOWN`](#dos-shutdown) [`RESTART`](#dos-restart)

**BASIC:** [`ABS`](#basic-abs) [`AND`](#basic-and) [`ASC`](#basic-asc) [`ATN`](#basic-atn) [`BIN$`](#basic-bin) [`CHAIN`](#basic-chain) [`CHAR`](#basic-char) [`CHR$`](#basic-chr) [`CIRCLE`](#basic-circle) [`CLEAR`](#basic-clear) [`CLOSE`](#basic-close) [`CLS`](#basic-cls) [`CMD`](#basic-cmd) [`COLOR`](#basic-color) [`COMMAND$`](#basic-command) [`CONT`](#basic-cont) [`CONTINUE`](#basic-continue) [`COS`](#basic-cos) [`DATA`](#basic-data) [`DEEK`](#basic-deek) [`DEF`](#basic-def) [`DIM`](#basic-dim) [`DO`](#basic-do) [`DOKE`](#basic-doke) [`ELSE`](#basic-else) [`END`](#basic-end) [`EXIT`](#basic-exit) [`EXP`](#basic-exp) [`FILES`](#basic-files) [`FN`](#basic-fn) [`FOR`](#basic-for) [`FRAME`](#basic-frame) [`FRE`](#basic-fre) [`GET`](#basic-get) [`GOSUB`](#basic-gosub) [`GOTO`](#basic-goto) [`HELP`](#basic-help) [`HEX$`](#basic-hex) [`IF`](#basic-if) [`INPUT`](#basic-input) [`INPUT#`](#basic-input-1) [`INSTR`](#basic-instr) [`INT`](#basic-int) [`JOY`](#basic-joy) [`KEYHELD`](#basic-keyheld) [`KILL`](#basic-kill) [`LABELS`](#basic-labels) [`LCASE$`](#basic-lcase) [`LEFT$`](#basic-left) [`LEN`](#basic-len) [`LINE`](#basic-line) [`LIST`](#basic-list) [`LOAD`](#basic-load) [`LOCATE`](#basic-locate) [`LOG`](#basic-log) [`LOOP`](#basic-loop) [`MEMCPYMV`](#basic-memcpymv) [`MEMCPYVM`](#basic-memcpyvm) [`MID$`](#basic-mid) [`MOD`](#basic-mod) [`MOUSE`](#basic-mouse) [`NAME`](#basic-name) [`NEW`](#basic-new) [`NEXT`](#basic-next) [`NOT`](#basic-not) [`ON`](#basic-on) [`OPEN`](#basic-open) [`OR`](#basic-or) [`PALETTE`](#basic-palette) [`PAUSE`](#basic-pause) [`PEEK`](#basic-peek) [`PI`](#basic-pi) [`POINT`](#basic-point) [`POKE`](#basic-poke) [`POS`](#basic-pos) [`PRINT`](#basic-print) [`PRINT#`](#basic-print-1) [`PSET`](#basic-pset) [`QUIT`](#basic-quit) [`READ`](#basic-read) [`RECT`](#basic-rect) [`REM`](#basic-rem) [`RESTORE`](#basic-restore) [`RETURN`](#basic-return) [`RIGHT$`](#basic-right) [`RND`](#basic-rnd) [`RPT$`](#basic-rpt) [`RUN`](#basic-run) [`SAVE`](#basic-save) [`SCREEN`](#basic-screen) [`SGN`](#basic-sgn) [`SHL`](#basic-shl) [`SHR`](#basic-shr) [`SIN`](#basic-sin) [`SOUND`](#basic-sound) [`SPRITE`](#basic-sprite) [`SPRITEHIT`](#basic-spritehit) [`SQR`](#basic-sqr) [`ST`](#basic-st) [`STEP`](#basic-step) [`STOP`](#basic-stop) [`STR$`](#basic-str) [`SYS`](#basic-sys) [`TAB`](#basic-tab) [`TAN`](#basic-tan) [`TEXTAT`](#basic-textat) [`THEN`](#basic-then) [`TO`](#basic-to) [`UCASE$`](#basic-ucase) [`VAL`](#basic-val) [`VLOAD`](#basic-vload) [`VMEMSET`](#basic-vmemset) [`VPEEK`](#basic-vpeek) [`VPOKE`](#basic-vpoke) [`WAIT`](#basic-wait) [`XOR`](#basic-xor)

**XBASE:** [`!`](#xbase-) [`?`](#xbase--1) [`@`](#xbase--2) [`ABS`](#xbase-abs) [`ACCEPT`](#xbase-accept) [`APPEND`](#xbase-append) [`APPFROM`](#xbase-appfrom) [`ASC`](#xbase-asc) [`AT`](#xbase-at) [`BOF`](#xbase-bof) [`BOX`](#xbase-box) [`BROWSE`](#xbase-browse) [`CANCEL`](#xbase-cancel) [`CASE`](#xbase-case) [`CENTER`](#xbase-center) [`CHANGING`](#xbase-changing) [`CHR`](#xbase-chr) [`CLEAR`](#xbase-clear) [`CLOSE`](#xbase-close) [`CLS`](#xbase-cls) [`COLORBG`](#xbase-colorbg) [`COLORFG`](#xbase-colorfg) [`CONTINUE`](#xbase-continue) [`COPY`](#xbase-copy) [`COUNT`](#xbase-count) [`CREATE`](#xbase-create) [`DATE`](#xbase-date) [`DB`](#xbase-db) [`DELETE`](#xbase-delete) [`DELETED`](#xbase-deleted) [`DISPLAY`](#xbase-display) [`DO`](#xbase-do) [`DOCASE`](#xbase-docase) [`EDIT`](#xbase-edit) [`ELSE`](#xbase-else) [`ENDCASE`](#xbase-endcase) [`ENDDO`](#xbase-enddo) [`ENDIF`](#xbase-endif) [`ENDPROC`](#xbase-endproc) [`EOF`](#xbase-eof) [`EXPRESSIONS`](#xbase-expressions) [`FILE`](#xbase-file) [`FIND`](#xbase-find) [`FOUND`](#xbase-found) [`FUNCTIONS`](#xbase-functions) [`GET`](#xbase-get) [`GO`](#xbase-go) [`GOSUB`](#xbase-gosub) [`GOTO`](#xbase-goto) [`HELP`](#xbase-help) [`IF`](#xbase-if) [`IIF`](#xbase-iif) [`INDEX`](#xbase-index) [`INDEXES`](#xbase-indexes) [`INKEY`](#xbase-inkey) [`INLIST`](#xbase-inlist) [`INPUT`](#xbase-input) [`INSTR`](#xbase-instr) [`INT`](#xbase-int) [`KEYS`](#xbase-keys) [`LASTKEY`](#xbase-lastkey) [`LEFT`](#xbase-left) [`LEN`](#xbase-len) [`LIST`](#xbase-list) [`LOCATE`](#xbase-locate) [`LOOP`](#xbase-loop) [`LOWER`](#xbase-lower) [`LTRIM`](#xbase-ltrim) [`MACROS`](#xbase-macros) [`MENU`](#xbase-menu) [`MOD`](#xbase-mod) [`MODIFY`](#xbase-modify) [`MODSTRU`](#xbase-modstru) [`MOVING`](#xbase-moving) [`ON`](#xbase-on) [`OPERATORS`](#xbase-operators) [`OTHERWISE`](#xbase-otherwise) [`PACK`](#xbase-pack) [`PARAMETERS`](#xbase-parameters) [`PICTURE`](#xbase-picture) [`POP`](#xbase-pop) [`POPUP`](#xbase-popup) [`PROC`](#xbase-proc) [`PROCEDURE`](#xbase-procedure) [`PROGRAMS`](#xbase-programs) [`PROMPT`](#xbase-prompt) [`PUSH`](#xbase-push) [`QUIT`](#xbase-quit) [`EXIT`](#xbase-exit) [`READ`](#xbase-read) [`RECALL`](#xbase-recall) [`RECCOUNT`](#xbase-reccount) [`RECNO`](#xbase-recno) [`REG`](#xbase-reg) [`REINDEX`](#xbase-reindex) [`RELEASE`](#xbase-release) [`REPLACE`](#xbase-replace) [`REPLICATE`](#xbase-replicate) [`RESTORE`](#xbase-restore) [`RETURN`](#xbase-return) [`RIGHT`](#xbase-right) [`ROUND`](#xbase-round) [`RUN`](#xbase-run) [`SAVE`](#xbase-save) [`SAY`](#xbase-say) [`SCOPE`](#xbase-scope) [`SCREENS`](#xbase-screens) [`SELECT`](#xbase-select) [`SET`](#xbase-set) [`SHELL`](#xbase-shell) [`SHOWING`](#xbase-showing) [`SKIP`](#xbase-skip) [`SPACE`](#xbase-space) [`STORE`](#xbase-store) [`STR`](#xbase-str) [`SUBSTR`](#xbase-substr) [`SUM`](#xbase-sum) [`TABLES`](#xbase-tables) [`TIME`](#xbase-time) [`TRIM`](#xbase-trim) [`UPPER`](#xbase-upper) [`USE`](#xbase-use) [`VAL`](#xbase-val) [`VARIABLES`](#xbase-variables) [`WAIT`](#xbase-wait) [`ZAP`](#xbase-zap)

## DOS

`HELP NAME` at the DOS prompt shows the same text.

### DOS HELP

```text
HELP [-F file] [topic | -R]
  Prints the help on topic. With no topic it lists the topics.
  HELP SHELL tells about the shell's statements.
  -F file reads the help file file, whose name ends in HLP, in place of
  C:\sys\HELP.HLP. Its index is the same name with IDX in place of HLP.
  HELP -R remakes the topic index, C:\sys\HELP.IDX, after HELP.HLP is
  edited. Without a good index HELP still works, more slowly.
  A program with a topic here shows it for -H or -? first: TREE -? is
  HELP TREE.
  DOSBASIC and ROMSHELL do not. A shell statement takes -? alone: DIR -?.
  HELPBAS is the help of BASIC, HELPXBASE of XBASE and HELPSYSBAS of SysBAS.
  DISKFREE, DISKINFO, DATE, TIME, UPTIME, MEM, NETSTAT, NETTIME, VOL, WHERE
  and REG work at the prompt and in a script.
  EXIST is for scripts and prints nothing.
  Each puts its result in P1$ for a script to test.
  SILENT prints nothing, not even an error. An error empties P1$.
  Example:
    HELP DISKFREE
```

### DOS EXIST

```text
EXIST name                      (Script only)
  For scripts. Tells whether the file or directory name exists.
  Name is one file. Wildcards are not allowed.
  Sets P1$ to 1 or 0. Prints nothing.
  Example:
    EXIST DOCS\README.TXT
    IF P1$ = "1"
      PRINT "Found the readme"
    ENDIF
```

### DOS DISKFREE

```text
DISKFREE [d:] [SILENT]          (Command line or Script)
  Tells the free kilobytes of drive d, or of the current drive.
  Prints a line such as 877 KB free. Sets P1$ to the number, such as 877.
  At the prompt:
    DISKFREE C:
  In a script:
    DISKFREE C: SILENT
    PRINT P1$
```

### DOS DISKINFO

```text
DISKINFO [d:] [SILENT]          (Command line or Script)
  Tells the size of drive d, or of the current drive.
  Prints five numbers and sets P1$ to P5$ to them:
    P1$ KB total      P2$ KB free      P3$ bytes a cluster
    P4$ clusters      P5$ clusters free
  At the prompt:
    DISKINFO C:
  In a script:
    DISKINFO C: SILENT
    PRINT P2$ + " KB free of " + P1$
```

### DOS DATE

```text
DATE [yyyy-mm-dd] [SILENT]      (Command line or Script)
  Tells the date with its weekday, such as Sun 2026-10-18.
  With a date, sets the clock and prints nothing. The year is 2000 to 2099.
  Sets P1$ to the date, P2$ to the weekday,
  P3$ to P5$ to the year, month and day.
  At the prompt:
    DATE 2026-10-18
  In a script:
    DATE SILENT
    PRINT "Today is " + P1$
```

### DOS TIME

```text
TIME [hh:mm[:ss]] [SILENT]      (Command line or Script)
  Tells the time in 24 hours, such as 13:45:07.
  With a time, sets the clock and prints nothing.
  The seconds are 0 when left out.
  Sets P1$ to the time, P2$ to P4$ to the hours, minutes and seconds.
  At the prompt:
    TIME 13:45
  In a script:
    TIME SILENT
    PRINT "It is " + P1$
```

### DOS UPTIME

```text
UPTIME [SILENT]                 (Command line or Script)
  Tells the time since boot, such as 0 days 01:12:33.
  Sets P1$ to the seconds since boot, P2$ to the days, P3$ to the rest.
  At the prompt:
    UPTIME
  In a script:
    UPTIME SILENT
    PRINT "Up " + P1$ + " seconds"
```

### DOS MEM

```text
MEM [SILENT]                    (Command line or Script)
  Tells the free low RAM, the program area: 38655 bytes low RAM free.
  Tells the free 8 KB RAM banks, such as 53 banks free, 424 KB.
  Sets P1$ to the number of free banks and P2$ to the free low RAM bytes.
  At the prompt:
    MEM
  In a script:
    MEM SILENT
    PRINT "Free banks: " + P1$ + ", low RAM: " + P2$
```

### DOS NETSTAT

```text
NETSTAT [SILENT]                (Command line or Script)
  Tells if the network is on, and this computer's address on it.
  It needs a TexElec Serial & ESP32 Network Card at $9FE0. On a Raspberry Pi
  the line network=on in x16bm.txt gives the X16 one.
  The card has no address while it joins the network. Try again after some
  seconds.
  With a connection open NETSTAT cannot ask for the address.
  Sets P1$ to the address, or to an empty string when it is not known.
  The exit code is 0 with the network on, and 1 with no network.
  At the prompt:
    NETSTAT
  In a script:
    NETSTAT SILENT
    IF P1$ <> "" PRINT "Online at " + P1$
```

### DOS NETTIME

```text
NETTIME [SILENT]                (Command line or Script)
  Sets the clock to the time of the network, and prints it.
  It needs a TexElec Serial & ESP32 Network Card at $9FE0, on a network with
  the internet. HELP NETSTAT tells how a Raspberry Pi gives the X16 one.
  The card has no time while it joins the network. Try again after some
  seconds.
  The time is in the card's time zone. On a Raspberry Pi the lines timezone=
  and summertime= in x16bm.txt set it. The Pi also sets the clock by itself
  once after each start. A real card takes the modem command AT&T"EST".
  With a connection open NETTIME cannot ask for the time.
  Sets P1$ to the date and P2$ to the time, or both to empty strings when
  the clock is not set.
  The exit code is 0 with the clock set, and 1 otherwise.
  At the prompt:
    NETTIME
  In a script:
    NETTIME SILENT
    IF P1$ = "" PRINT "No time from the network"
```

### DOS SI

```text
SI                              (Command line or Script)
  Prints what is in the computer, a line each: the CPU and its speed, the
  version of 6502DOS, the version of VERA, the RAM and its free banks, the
  size of the card, and the date and time.
  The speed test takes about a second.
  Example:
    SI
```

### DOS CONCOLOR

```text
CONCOLOR                        (Command line or Script)
  Sets the color of the screen's text to the one of the theme. Prints
  nothing. The key THEME of the settings names the theme, a file of
  C:\sys\themes: DARK, LIGHT or GRAY. C:\startup.cmd runs CONCOLOR.
  Exit code 1 is a key THEME that is missing, and 2 a theme file that is
  missing or has no such color. The color then stays.
  Example:
    REG THEME = LIGHT
    CONCOLOR
```

### DOS WHERE

```text
WHERE name [SILENT]             (Command line or Script)
  Tells the path of the program the shell runs for name.
  Prints a path such as C:\sys\HEAD.COM.
  A name with no extension is looked for as .SCOM, then .COM, then .CMD.
  Sets P1$ to the path, or to an empty string when nothing is found.
  At the prompt:
    WHERE HEAD
  In a script:
    WHERE HEAD SILENT
    IF P1$ = "" PRINT "No HEAD"
```

### DOS REG

```text
REG key [SILENT]                 (Command line or Script)
REG key = [value]
  Reads, sets or removes a key of the settings store, C:\6502DOS.REG.
  REG key prints the value. REG key = value sets it and prints nothing.
  REG key = removes the key.
  SILENT goes in capitals.
  A key is 1 to 32 characters. Case does not matter.
  A key read with a space in it is quoted.
  Key and value together are at most 240 characters.
  The words of an unquoted value are joined by one space.
  A value holds 9 arguments less those before it. A quoted value counts as
  one.
  Sets P1$ to the value. An error or a removed key empties P1$.
  Exit code 1 is a key not found, 2 no key given, 3 any other error.
  At the prompt:
    REG THEME = DARK BLUE
    REG THEME
  In a script:
    REG THEME SILENT
    IF P1$ = "DARK BLUE" PRINT "Dark"
```

### DOS VOL

```text
VOL [level] [SILENT]            (Command line or Script)
  Sets the volume of the bell, the sound of BEEP. Prints Volume and the level.
  level is 0 to 63. 0 is silent, and 63 the loudest.
  VOL level keeps the level in the key VOLUME of C:\6502DOS.REG.
  With no level, VOL sets the volume to the level it kept, or to 63.
  The computer starts at 63. VOL SILENT in C:\startup.cmd brings the kept
  level back at each start.
  SILENT goes in capitals.
  Sets P1$ to the level, such as 20.
  At the prompt:
    VOL 20
  In a script:
    VOL SILENT
    PRINT "The volume is " + P1$
```

### DOS SHELL

```text
The shell runs a line typed at the prompt, or a line of a script.
The first word is a statement, an alias or a program. Case does not matter.
  The statements, each with its topic:
  BEEP BIND CALL CD CHDIR CLS COLOR COPY DEL DELETE DIR ENDIF ENDREP EXIT
  FILES GOSUB GOTO IF INPUT LIST LOCATE MD MKDIR ONERROR PAUSE PRINT RD REM
  REN RENAME REPEAT RETURN RMDIR RUN SETSYS TYPE VER VERSION WAIT
  NAME -? shows the topic of a statement, as in DIR -?. REM -? is a comment.
  name = expression sets a variable. There is no LET.
  A program is a .SCOM, .COM or .CMD file. See HELP WHERE.
  See also HELP SCRIPTS, VARIABLES, EXPRESSIONS, REDIRECT and PROMPT.
  C:\sys\ROMSHELL.COM, the shell as a program, takes one switch:
    -N skips C:\STARTUP.CMD.
    -S asks [Y,N]? before each line of C:\STARTUP.CMD. N skips the line.
    -C line skips C:\STARTUP.CMD, runs line and the script it starts,
       then ends.
  Example:
    RUN C:\sys\ROMSHELL.COM -C DIR
```

### DOS ROMSHELL

```text
ROMSHELL starts the shell again, over this one. EXIT comes back. HELP SHELL
tells its switches.
```

### DOS CMDSHELL

```text
CMDSHELL is the same shell as ROMSHELL, run from RAM. See HELP SHELL.
```

### DOS SCRIPTS

```text
A script is a text file NAME.CMD of shell lines. Typing NAME runs it.
  The words after NAME go in P1$ to P9$, one each.
  C:\STARTUP.CMD runs when the shell starts.
  A line holds up to 127 characters. Lines end in LF or CR LF.
  An error prints its message and the line, such as in C:\T.CMD line 3,
  and ends the script. See HELP ONERROR.
  Ctrl+C asks Terminate CMD job (Y/N)? Y ends the script.
  A program run from a script goes back to it. A script run from a script
  ends the first one. CALL runs a script and goes back. See HELP CALL.
  A label is a name of 2 characters or more and a colon, on its own line.
  IF blocks, REPEAT, GOTO and GOSUB work only in a script.
```

### DOS VARIABLES

```text
The variables of the shell:
  A to Z hold whole numbers. A$ to Z$ hold strings of up to 255 characters.
  P1$ to P9$ hold the words after a program's name. A command such as
  DISKFREE puts its results there. Running a program empties them first.
  PATH$, PROMPT$, EDITOR$ and TEMP$ are the system variables. See HELP SETSYS.
  CURDIR$ is the current drive and directory. It is read only.
  name = expression sets a variable.
  Examples:
    A = 5
    A$ = CURDIR$ + "\DOCS"
```

### DOS EXPRESSIONS

```text
The numbers and the strings of the shell:
  A number is whole, from -32768 to 32767. It takes + - * / and brackets.
  * and / come before + and -. / gives a whole number.
  A color name such as RED is a number. See HELP COLORS.
  A string is text in quotes, a string variable or CURDIR$. + joins strings,
  up to 255 characters. A quote with no closing quote runs to the line end.
  A file name may be a string, so a variable can hold it: DELETE A$
  Examples:
    A = (B + 2) * 3
    A$ = "C:\" + P1$
```

### DOS PRINT

```text
PRINT [item] [; item]...        (Command line or Script)
  Prints numbers and strings, then a new line. A ; between items adds
  nothing. A ; at the end keeps the cursor on the line.
  A number prints with no spaces around it.
  Examples:
    PRINT "A is "; A
    PRINT "Name: " + A$;
```

### DOS INPUT

```text
INPUT variable                  (Command line or Script)
  Prints ? and reads a line into variable. A number variable takes the
  number the line starts with, or 0.
  Examples:
    INPUT A$
    INPUT N
```

### DOS IF

```text
IF condition [THEN] statement   (Command line or Script)
IF condition [THEN] ... ENDIF   (Script only)
  Runs statement when condition holds. There is no ELSE.
  The condition compares two numbers or two strings with =, <>, <, >, <= or
  >=. Strings compare by character code, so case counts.
  A condition alone on its line starts a block up to its ENDIF. When the
  condition fails, the lines of the block are skipped. Blocks nest.
  Examples:
    IF A > 9 PRINT "Big"
    IF A > 9 THEN PRINT "Big"
    IF P1$ = ""
      PRINT "Give a name"
      EXIT
    ENDIF
```

### DOS ENDIF

```text
ENDIF ends an IF block. See HELP IF.
```

### DOS REPEAT

```text
REPEAT count ... ENDREP         (Script only)
  Runs the lines up to the ENDREP count times. count is 1 to 255. Below 1
  the lines are skipped. Loops nest.
  Up to 16 loops and GOSUBs are open at once. A GOTO out of a loop leaves
  it open.
  Example:
    REPEAT 3
      PRINT "Hello"
    ENDREP
```

### DOS ENDREP

```text
ENDREP ends a REPEAT loop. See HELP REPEAT.
```

### DOS GOTO

```text
GOTO label                      (Script only)
  Goes on at the line after the line label:. The label is looked for from
  the start of the script. A label not found gives Label not found.
  Example:
    IF P1$ = "" GOTO usage
    PRINT "Name: " + P1$
    EXIT
    usage:
    PRINT "Give a name"
```

### DOS GOSUB

```text
GOSUB label                     (Script only)
  Goes to label as GOTO does. RETURN goes back to the line after the GOSUB.
  GOSUBs nest. RETURN with no GOSUB gives RETURN without GOSUB.
  Example:
    GOSUB show
    EXIT
    show:
    PRINT "In show"
    RETURN
```

### DOS RETURN

```text
RETURN ends a GOSUB. See HELP GOSUB.
```

### DOS ONERROR

```text
ONERROR 1   or   ONERROR 0      (Script only)
  ONERROR 1: after an error the script goes on at the next line.
  ONERROR 0: an error ends the script. A script starts with ONERROR 0.
  Example:
    ONERROR 1
    DELETE OLD.TXT
    ONERROR 0
```

### DOS EXIT

```text
EXIT                            (Command line or Script)
  Ends the script. At the prompt it ends the shell.
```

### DOS REM

```text
REM text   or   ' text   or   // text
  A comment. The shell skips the rest of the line.
```

### DOS RUN

```text
RUN name [arguments]            (Command line or Script)
  Runs the program or script name, as typing name does. In a script, the
  script ends there. name may be a string, so a variable can hold it.
  Example:
    RUN A$ DOCS\README.TXT
```

### DOS CALL

```text
CALL name [arguments]           (Command line or Script)
  Runs the program or script name, as typing name does. A script called
  from a script runs to its end or its EXIT. Then the first script goes on
  at the line after the CALL, with its ONERROR, GOSUBs and loops.
  P1$ to P9$ hold the called script's words, not the first script's.
  A called script cannot CALL. That gives Insufficient memory.
  An error or Ctrl+C that ends the called script ends the first one too.
  name may be a string, so a variable can hold it.
  Example:
    CALL BACKUP DOCS
```

### DOS FILES

```text
FILES [pattern]   or   DIR      (Command line or Script)
  Lists the names that match pattern, or the current directory. Each name
  has its size or <DIR>. The count of names comes last.
  A directory as pattern lists the names in it.
  Examples:
    FILES
    DIR DOCS\*.TXT
```

### DOS DIR

```text
DIR is the same as FILES. See HELP FILES.
```

### DOS LIST

```text
LIST name   or   TYPE name      (Command line or Script)
  Prints the file name.
  Example:
    LIST DOCS\README.TXT
```

### DOS TYPE

```text
TYPE is the same as LIST. See HELP LIST.
```

### DOS COPY

```text
COPY source target              (Command line or Script)
  Copies the file source to target. A target that is a directory takes the
  file under its own name. A source with * or ? copies each file that
  matches, and target must be a directory. Prints the count of files.
  Examples:
    COPY HELLO.TXT HI.TXT
    COPY DOCS\*.TXT BAK
```

### DOS CHDIR

```text
CHDIR name   or   CD name       (Command line or Script)
  Makes directory name the current directory.
  Examples:
    CHDIR DOCS
    CD ..
    CD \
```

### DOS CD

```text
CD is short for CHDIR. See HELP CHDIR.
```

### DOS DELETE

```text
DELETE name   or   DEL name     (Command line or Script)
  Deletes the file name.
  Example:
    DELETE NEW\HI.TXT
```

### DOS DEL

```text
DEL is short for DELETE. See HELP DELETE.
```

### DOS MKDIR

```text
MKDIR name   or   MD name       (Command line or Script)
  Makes the directory name.
  Example:
    MKDIR NEW
```

### DOS MD

```text
MD is short for MKDIR. See HELP MKDIR.
```

### DOS RMDIR

```text
RMDIR name   or   RD name       (Command line or Script)
  Removes the directory name. The directory must be empty.
  Example:
    RMDIR NEW
```

### DOS RD

```text
RD is short for RMDIR. See HELP RMDIR.
```

### DOS RENAME

```text
RENAME old new  or  REN old new (Command line or Script)
  Renames the file old to new.
  Example:
    RENAME NEW\HELLO.TXT NEW\HI.TXT
```

### DOS REN

```text
REN is short for RENAME. See HELP RENAME.
```

### DOS VERSION

```text
VERSION   or   VER              (Command line or Script)
  Prints the version of 6502DOS, such as 6502DOS V0.1.7 Beta 7.
  Example:
    VERSION
```

### DOS VER

```text
VER is short for VERSION. See HELP VERSION.
```

### DOS SETSYS

```text
SETSYS [name = value]           (Command line or Script)
  Sets a system variable. With nothing after it, lists them.
  The system variables are PATH$, PROMPT$, EDITOR$ and TEMP$. They outlast a
  program. CURDIR$ is the current directory, read only.
  PATH$ holds the directories searched for a program, separated by ;.
  TEMP$ is the directory of the pipe files. Empty puts them in the root.
  Examples:
    SETSYS TEMP$ = "C:\TMP"
    PATH$ = "C:\sys"
```

### DOS BIND

```text
BIND [name = command]           (Command line or Script)
  Makes name run command. The words typed after name follow the command.
  BIND alone lists the names. An empty command removes name.
  The commands share 255 characters.
  After BIND H = HELP, typing H IF runs HELP IF.
  Examples:
    BIND H = HELP
    BIND H =
```

### DOS COLOR

```text
COLOR foreground[, background]  (Command line or Script)
  Sets the color of the text printed after it. Each value is 0 to 15.
  With no background, the current background stays.
  The color names are numbers too. See HELP COLORS.
  Examples:
    COLOR WHITE, BLUE
    COLOR 5, 0
    COLOR WHITE
```

### DOS COLORS

```text
The color names, for COLOR and in any number:
  BLACK    0    PURPLE   4    ORANGE    8    GRAY       12
  WHITE    1    GREEN    5    BROWN     9    LIGHTGREEN 13
  RED      2    BLUE     6    LIGHTRED 10    LIGHTBLUE  14
  CYAN     3    YELLOW   7    DARKGRAY 11    LIGHTGRAY  15
  Example:
    PRINT LIGHTGRAY * 16 + WHITE
```

### DOS CLS

```text
CLS                             (Command line or Script)
  Clears the screen.
```

### DOS BEEP

```text
BEEP                            (Command line or Script)
  Prints character 7, the bell.
```

### DOS LOCATE

```text
LOCATE row, column              (Command line or Script)
  Moves the cursor to row 0 to 29 and column 0 to 79, from the top left.
  Example:
    LOCATE 10, 20
```

### DOS WAIT

```text
WAIT seconds                    (Command line or Script)
  Waits that many seconds. A key does not end the wait. Ctrl+C does.
  Example:
    WAIT 2
```

### DOS PAUSE

```text
PAUSE                           (Command line or Script)
  Waits for a key. Prints nothing.
  Example:
    PRINT "Press a key"
    PAUSE
```

### DOS PROMPT

```text
The keys and the quotes at the prompt:
  Left and Right move the cursor in the line. Home goes to its start and End
  after its last character.
  A typed character goes in at the cursor. Ins changes to overwrite, where it
  takes the place of the one there, and back. The cursor is a half block then.
  Each new line starts in insert.
  Del deletes the character at the cursor, and Backspace the one before it.
  Enter takes the whole line, wherever the cursor is.
  Tab completes the last word: a file or a directory, or, as the first word,
  a statement or a .SCOM, .COM or .CMD program on PATH$. Each Tab gives the
  next match, and Shift+Tab the one before.
  After CD, CHDIR, RD and RMDIR, Tab gives directories only. As the first
  word it leaves out ENDIF, ENDREP, GOSUB, GOTO, IF, INPUT, ONERROR, PAUSE,
  REM, REPEAT, RETURN and WAIT.
  Up brings back the line before, and Down the line after. The last 8 lines
  are kept.
  A name with a space goes in quotes. Tab puts a match with a space in quotes.
  A program gets a quoted name such as "MY FILE.TXT" whole in P1$ to P9$.
  Its command tail drops the quotes.
  PROMPT$ is the prompt. $P is the current drive and directory, $N the drive,
  $G >, $L <, $B |, $Q =, $_ a new line and $$ $. Empty shows C>.
  Examples:
    COPY HELLO.TXT "MY FILE.TXT"
    SETSYS PROMPT$ = "$P$G"
```

### DOS REDIRECT

```text
statement > file    or   >> file       or   < file
statement TO file   or   APPEND file   or   FROM file
statement | statement           (Command line or Script)
  > or TO sends the output of statement to file, made new.
  >> or APPEND adds the output to the end of file, made new when missing.
  < or FROM reads the input of statement from file.
  | sends the output of a statement to the input of the next.
  A statement takes one file. In the condition of IF, > and < compare.
  In quotes they are text: GREP ">" NOTES.TXT
  The pipe files are PIPE1.$$$ and PIPE2.$$$ in TEMP$.
  TO, APPEND and FROM are words of their own, outside quotes.
  Examples:
    FILES > LIST.TXT
    PRINT "Done" >> LOG.TXT
    FILES TO LIST.TXT
    LIST DOCS\LONG.TXT | GREP -n x | MORE
```

### DOS TO

```text
TO is a redirect, the same as >. See HELP REDIRECT.
```

### DOS APPEND

```text
APPEND is a redirect, the same as >>. See HELP REDIRECT.
```

### DOS FROM

```text
FROM is a redirect, the same as <. See HELP REDIRECT.
```

### DOS VIEW

```text
VIEW name                       (Command line only)
  Shows the text file name a page at a time.
  Up and Down move a line. PgUp and PgDn move a page. Space moves a page down.
  Home goes to the first line, End to the last page.
  Left and Right move the view 8 columns sideways.
  W turns wrap on and off.
  F or / asks for a text and finds it, in any case. N finds the next one.
  Q or Esc ends it.
  The colors come from the theme REG THEME names.
  Example:
    VIEW DOCS\README.TXT
```

### DOS BMXVIEW

```text
BMXVIEW [-T n] [-K] file        (Command line or Script)
  Shows the BMX picture file on the whole screen.
  File is also a text file with the name of a picture on each line. Left and
  Right show the picture before and the next one. A name without a folder is
  in the current folder.
  Esc ends it.
  -T n ends it after n seconds, 1 to 1092. -K ends it at any key.
  With both, the first of the two ends it. They are for scripts and programs.
  A picture is 320 or 640 pixels wide, at most 480 high and not compressed.
  Its pixels take at most 76800 bytes: 320 by 240 in 256 colors, or 640 by 480
  in 4.
  Examples:
    BMXVIEW C:\games\moonbase\MOONBASE-TITLE.BMX
    BMXVIEW -T 5 -K C:\games\moonbase\MOONBASE-TITLE.BMX
```

### DOS EDIT

```text
EDIT [name]                     (Command line only)
  Edits the text file name, or a new text UNTITLED, with menus and dialogs.
  F10 or Alt with a menu's letter opens a menu.
  Shift and a cursor key select. Ctrl+X cuts, Ctrl+C copies, Ctrl+V pastes.
  Ctrl+F finds, F3 finds again, Ctrl+R changes. Ctrl+S saves.
  Shift+F1 shows a topic of this help. Ctrl+Q ends it.
  The text holds 65535 bytes. Options, Display sets the colors and the tab
  stops, kept in C:\6502DOS.INI.
  EDIT is in C:\source\sysbas\EDIT, which is not on the path. TED is.
  Example:
    C:\source\sysbas\EDIT\EDIT DOCS\README.TXT
```

### DOS TED

```text
TED [name]                      (Command line only)
  Edits the text file name on the full screen, a smaller editor than EDIT.
  Without a name it asks for one. An empty answer ends it.
  F1 shows the keys. Shift and a cursor key select. Ctrl+X cuts,
  Ctrl+C copies, Ctrl+V pastes. Ctrl+S saves. Ctrl+Q ends it.
  Shift+F1 shows a topic of this help.
  The colors come from the theme REG THEME names.
  Example:
    TED DOCS\README.TXT
```

### DOS XT

```text
XT                              (Command line only)
  A file manager after XTree: the folders at the left, the files at the right.
  The bottom rows show the commands. Hold Ctrl or Alt to see more of them.
  Tab moves between the panes. F sets the filespec. A shows the free space.
  Folders: Enter logs and expands, - collapses. M makes a folder. R renames
    and D deletes the folder. S or G shows the files of every logged folder,
    and B those of the branch.
  Files: T tags and U untags. V runs VIEW, or BMXVIEW on a .BMX picture, and
    E runs TED. C copies, M moves, R renames and D deletes the file. Alt-X
    runs a .COM file.
  Ctrl: T tags, U untags and N flips the files that match the filespec. W tags
    by a wildcard. C copies, O moves and D deletes the tagged files. V views
    them in turn. F finds files on the disk. S untags the tagged files that do
    not hold a text.
  Alt: F3 reads the disk again. S picks the sort. T tags the branch and U
    untags all. R forgets a folder. P deletes a branch. J goes to a path.
    F10 picks the theme and the sort, kept in [XT] of C:\6502DOS.INI.
  In a prompt, Up lists the last answers. F2 points at a folder in the tree.
  Q ends it. Alt-Q ends it in the selected folder.
  Example:
    XT
```

### DOS TREE

```text
TREE [d:][path] [-F]            (Command line only)
  Draws every directory below path, or below the root, as a tree.
  -F lists the files of each directory too.
  Example:
    TREE C:\DOCS -F
```

### DOS MORE

```text
MORE [file]                     (Command line only)
  Shows file, or the input, a screen at a time.
  -- More -- waits for a key. Ctrl+C ends it.
  Examples:
    MORE DOCS\README.TXT
    LIST DOCS\README.TXT | MORE
```

### DOS HEAD

```text
HEAD [-n count] [file]          (Command line only)
  Writes the first count lines of file, or of the input.
  count is 10 when left out.
  Examples:
    HEAD -n 20 DOCS\LONG.TXT
    LIST DOCS\LONG.TXT | HEAD
```

### DOS TAIL

```text
TAIL [-n count] [file]          (Command line only)
  Writes the last count lines of file, or of the input.
  count is 10 when left out.
  Examples:
    TAIL -n 20 DOCS\LONG.TXT
    LIST DOCS\LONG.TXT | TAIL
```

### DOS GREP

```text
GREP [-i] [-n] [-v] [-c] pattern [file] (Command line only)
  Writes each line of file, or of the input, that matches pattern.
  ^ is the start of the line, $ its end, and . any character.
  [abc] is one of a, b and c, [a-z] one of a to z, and [^abc] any other.
  * after one of these matches it 0 or more times. \. matches a dot.
  -i ignores case. -n writes the line numbers.
  -v writes the lines that do not match. -c writes only the count.
  Examples:
    GREP -n "^Line 0[1-3]" DOCS\LONG.TXT
    LIST DOCS\LONG.TXT | GREP -c "x.*z"
```

### DOS XCOPY

```text
XCOPY source [target] [-s] [-e] [-p] [-l] [-y] (Command line only)
  Copies the files of directory source, or the files that match a pattern,
  to directory target, or to the current directory. A missing target is made.
  -s copies the directories below too. -e copies the empty ones as well.
  -p asks before each file. -l lists the files and copies nothing.
  -y overwrites a file with no question. Without -y a file that exists asks
  Overwrite path (Y/N/A)? A overwrites the rest.
  Esc at a question stops the copy.
  Examples:
    XCOPY C:\DOCS C:\BAK -s
    XCOPY DOCS\*.TXT BAK -sp
```

### DOS DELTREE

```text
DELTREE path [-y]               (Command line only)
  Deletes directory path with all its files and directories, then path.
  A path that is a file deletes the file. Hidden and system files go too.
  It asks Delete path and all it holds (Y/N)? first. -y does not ask.
  The root and the current directory cannot be deleted.
  A read-only file stops it with an error.
  Examples:
    DELTREE C:\OLD
    DELTREE TEMP -y
```

### DOS SUBST

```text
SUBST [drive: path | drive: -d]  (Command line only)
  Makes drive a name for directory path: drive:\X is path\X.
  drive is A:, B:, or a letter past the card's, up to H:.
  -d makes drive no drive. The current drive cannot be changed.
  With no parameters it lists the substituted drives.
  .. in drive:\ goes up past path. Host files do not support SUBST.
  Examples:
    SUBST E: C:\DOCS
    SUBST E: -d
```

### DOS CHKDSK

```text
CHKDSK [d:]                     (Command line or Script)
  Checks the FAT32 volume of drive d, or of the current drive. It only
  reads: it changes nothing on the card, whatever a message says.
  It prints Busy... and then works for some seconds.
  A problem prints the path of its file or directory, in 8.3 names, and:
    Is cross linked on cluster n         two files share that cluster
    Has invalid cluster, file truncated  its chain of clusters is broken
    Allocation error, size adjusted      its size does not fit its clusters
    Invalid sub-directory entry          a directory with no good cluster
    Too deep, not checked                more than 32 directories down
  Lost clusters are in use, but in no file.
  The last lines give the KB on the card, in files and free.
  Exit code 0 is no problem, 1 a card it cannot check, 3 a problem and 4 a
  bad command line.
  Examples:
    CHKDSK
    CHKDSK C: > REPORT.TXT
```

### DOS DOSBASIC

```text
DOSBASIC [file]                 (Command line only)
  Starts Microsoft BASIC, with words for the X16's screen, sprites and pads.
  With file it loads that program and runs it. Give the name with its .BAS.
  In BASIC, LOAD "NAME.BAS" loads a program, RUN runs it, and QUIT goes back
  to the shell.
  HELP in BASIC, or HELPBAS here, gives its help.
  C:\source\basic holds samples.
  Examples:
    DOSBASIC
    DOSBASIC C:\source\basic\GFXDEMO.bas
```

### DOS XBASE

```text
XBASE [file]                    (Command line only)
  Starts the database, with a dot as its prompt. It keeps tables of records,
  finds and sorts them, shows forms and runs programs.
  With file it runs that command file first. A name with no extension takes
  .PRG.
  HELP at the dot, or HELPXBASE here, gives its help. QUIT ends it.
  Its prompt has the keys of the shell's prompt. See HELP PROMPT.
  C:\source\xbase\bugs holds a sample.
  Examples:
    XBASE
    XBASE REPORT
```

### DOS HELPBAS

```text
HELPBAS [topic | -R]            (Command line only)
  Prints the help on the DOSBASIC keyword topic,
  from C:\sys\basic\HELPBAS.HLP.
  With no topic it lists the topics. Small letters are the same as capitals.
  HELPBAS -R remakes the topic index, C:\sys\basic\HELPBAS.IDX,
  after HELPBAS.HLP is edited. Without a good index HELPBAS still works,
  more slowly.
  Examples:
    HELPBAS PRINT
    HELPBAS str$
```

### DOS HELPXBASE

```text
HELPXBASE [topic | -R]             (Command line only)
  Prints the help on the DB command topic, from C:\sys\xbase\HELPXBASE.HLP.
  With no topic it lists the topics. Small letters are the same as capitals.
  HELPXBASE -R remakes the topic index, C:\sys\xbase\HELPXBASE.IDX, after
  HELPXBASE.HLP is edited. Without a good index HELPXBASE still works,
  more slowly.
  Examples:
    HELPXBASE
    HELPXBASE replace
```

### DOS HELPSYSBAS

```text
HELPSYSBAS [topic | -R]            (Command line only)
  Prints the help on the SysBAS topic, from C:\sys\sysbas\HELPSYSBAS.HLP.
  With no topic it lists the topics. Small letters are the same as capitals.
  START, LANGUAGE, COMMANDS, LIBRARIES and COMPILER list a chapter's topics.
  HELPSYSBAS -R remakes the topic index, C:\sys\sysbas\HELPSYSBAS.IDX, after
  HELPSYSBAS.HLP is edited. Without a good index HELPSYSBAS still works,
  more slowly.
  Examples:
    HELPSYSBAS COMMANDS
    HELPSYSBAS mid$
    HELPSYSBAS STRINGS | MORE
```

### DOS HDIR

```text
HDIR [d:][path] [-1..-9] [-l] [-n -e -d -s] [-t] [-a] [-c] (Command line only)
  Lists the directories and files of path, or of the current directory,
  as a grid in colors. A path such as DOCS\*.TXT lists the names that match.
  Directories come first. Names sort by name, case aside.
  -e sorts by extension, -d by date, -s by size, -n by name.
  -1 to -9 set the number of columns, 2 when left out.
  -l runs the names across each row. -t shows the dates.
  -a skips hidden and system names. -c clears the screen first.
  Switches may share one -: -2le.
  The listing stops at each full screen. Esc or Ctrl+C there ends it.
  Output to a file or to NUL has no colors and no stops.
  HDIR is in C:\sys.
  Examples:
    HDIR C:\DOCS -1t
    HDIR *.COM -s
```

### DOS HELPED

```text
HELPED [name]                   (Command line only)
  Edits the text file name, or README.TXT, in a form. The text is 2047
  bytes at most. A longer file loads cut, and Save then writes nothing.
  Folder picks the current directory or C:\sys.
  With Backup checked, Save first renames the old file to NAME.BAK.
  Theme picks Dark, Light or Gray. It takes effect at the next button.
  Tab and Shift+Tab move between the controls.
  Alt+L loads, Alt+S saves. Alt+Q or Esc ends without saving.
  The last row tells what Load and Save did.
  HELPED is in C:\sys.
  Example:
    HELPED HDIR.TXT
```

### DOS THEMED

```text
THEMED [name]                   (Command line only)
  Builds a color theme for GUI programs in the file name, or CUSTOM.GTH.
  A name with no extension takes .GTH. The file loads at the start when it
  exists. Else the theme starts as Dark.
  Up and Down choose a role. Left and Right step its color. Tab switches
  between the background and the foreground. 1, 2 and 3 start again from
  Dark, Light and Gray.
  L loads and S saves. A dialog asks for the file name first; Esc there
  keeps the name. A file not found, or one that cannot be written, shows a
  message. Save asks before it writes over a file.
  Esc ends. When the theme is not saved, a dialog asks first.
  A theme file is 13 bytes, a color for each role: background * 16 +
  foreground.
  THEMED is in C:\sys.
  Example:
    THEMED BLUE.GTH
```

### DOS FONT

```text
FONT file                       (Command line or Script)
  Loads the font file, and the text on the screen shows in it.
  file is 2048 bytes: 256 characters of 8 bytes, a byte for each row.
  C:\sys\themes holds two: GUI.F08 and CP437.F08. FONTEDIT makes others.
  The font stays until the next reset, or until a program ends that changed
  the text screen itself.
  Exit code 1 is a bad command line or a file of another size, and 2 a file
  that does not open.
  Example:
    FONT C:\sys\themes\CP437.F08
```

### DOS FONTEDIT

```text
FONTEDIT [file]                 (Command line only)
  Edits a font for FONT, 256 characters of 8 by 8 pixels. A name with no
  extension takes .F08. Without a name it starts with the screen's font.
  The grid at the left is one character. The map at the right has them all.
  Tab goes from one to the other.
  Grid: the arrows move and Space turns the pixel on or off. I inverts,
    H mirrors, V flips and C clears the character. U undoes the last change,
    and R brings back the character of the file.
  Map: the arrows or a typed character pick one, and Enter goes to the grid.
  PgUp and PgDn go to the character before and after. Ctrl and an arrow roll
  the pixels. Ctrl+C copies the character and Ctrl+V pastes it.
  F2 saves, F3 opens, F4 saves under a new name. F5 shows the font on the
  whole screen while you edit. F6 takes characters from another font, and F7
  writes the font as ca65 source. Esc ends it.
  FONTEDIT is in C:\source\sysbas\FONTEDIT, which is not on the path.
  Example:
    C:\source\sysbas\FONTEDIT\FONTEDIT C:\sys\themes\CP437.F08
```

### DOS SPRITEEDIT

```text
SPRITEEDIT [file]               (Command line only)
  Edits a sheet of sprite frames, 8 to 64 pixels across and down, in 16 or
  256 colors. A name with no extension takes .SPR. Without a name the sheet is
  UNTITLED.SPR, with one empty frame.
  The arrows move in the grid. Space paints, and held with an arrow it draws a
  line. F fills an area.
  [ and ] pick the color, and - and + the 16 colors of the palette in use.
  P edits the color: Up and Down pick red, green or blue, and Left and Right
  change it.
  W and H change the width and the height of all frames, and M the number of
  colors.
  PgUp and PgDn show the frame before and after. A adds a copy of the frame,
  and D deletes it.
  F2 saves, F3 opens, F4 saves under a new name. F5 saves the 16 colors as a
  .PAL file, and F6 loads one.
  F10, or Alt with a menu's letter, opens a menu. Esc ends it.
  Example:
    SPRITEEDIT SHIPS
```

### DOS SPRDEMO

```text
SPRDEMO                         (Command line only)
  Moves a ball, a sprite, over the text. The arrows move it, and with Ctrl
  held they move it fast. Space changes its colors. Enter puts it behind the
  text or in front of it. Esc ends it.
  Example:
    SPRDEMO
```

### DOS GUIDEMO

```text
GUIDEMO                         (Command line only)
  Shows the forms, menus, lists and dialogs a SysBAS program can have.
  F10, or Alt with a menu's letter, opens a menu. Alt with a button's letter
  presses the button. Program, Memory shows how the RAM is used.
  Esc ends it. The source is C:\source\sysbas\GUIDEMO\GUIDEMO.SYB.
  Example:
    GUIDEMO
```

### DOS ZIP

```text
ZIP [-r] archive files          (Command line only)
  Adds files to the ZIP archive, and makes the archive when it is missing.
  files are up to 8 names or patterns with * and ?. An archive name with
  no . gets .ZIP.
  A folder adds an entry for itself. -r adds the files and folders in it
  too, down to 16 folders deep. Hidden and system files are left out.
  A file whose name is in the archive already replaces that entry.
  Each file is deflated, and its line tells the saving in percent. A file
  of up to 32768 bytes that deflate does not shrink is stored.
  ZIP is in C:\sys.
  Examples:
    ZIP GAMES *.PRG
    ZIP -r C:\BACKUP DOCS SRC\*.SYB
```

### DOS UNZIP

```text
UNZIP [-o] [-d folder] archive [names] (Command line only)
UNZIP -l archive [names]
  Extracts the entries of the ZIP archive into the current folder, or into
  folder with -d, and makes the folders their names hold.
  names are names or patterns with * and ?, in any case, and pick the
  entries. With no names every entry is picked.
  -o replaces a file that exists. Without -o UNZIP asks: y replaces it,
  A replaces it and every one after, N keeps it and every one after.
  An entry whose name has a drive or a .. folder is skipped.
  -l lists the entries with their lengths, dates and times.
  An archive name with no . that does not open gets .ZIP.
  UNZIP is in C:\sys.
  Examples:
    UNZIP GAMES
    UNZIP -o -d C:\GAMES GAMES.ZIP *.PRG
    UNZIP -l GAMES.ZIP DOCS\*.TXT
```

### DOS PUSHD

```text
PUSHD [folder] [-L] [-C] [-H]   (Command line only)
  Saves the current folder on the folder stack, then changes to folder and
  its drive. With no folder it saves the current folder and stays there.
  The stack holds 6 folders, kept in C:\6502DOS.REG. POPD takes the last
  one off. The startup script empties it.
  -L lists the stack, the newest first. -C empties it. -H or -? shows this
  help. A switch takes either case, and goes alone.
  Examples:
    PUSHD C:\DOCS
    PUSHD -L
```

### DOS POPD

```text
POPD [-L] [-C] [-H]             (Command line only)
  Takes the last folder PUSHD saved off the folder stack, and changes to it
  and its drive.
  -L lists the stack, the newest first. -C empties it. -H or -? shows this
  help. A switch takes either case, and goes alone.
  Examples:
    POPD
    POPD -C
```

### DOS SHUTDOWN

```text
SHUTDOWN [-NOW]                 (Command line only)
  Turns the computer off after a count of 30 seconds.
  Any key stops the count, and the power stays on.
  -NOW turns the computer off with no count.
  Exit code 1 is a power that did not go off, 2 a count that a key stopped.
  Examples:
    SHUTDOWN
    SHUTDOWN -NOW
```

### DOS RESTART

```text
RESTART                         (Command line only)
  Restarts the computer at once, with no question.
  A Raspberry Pi with X16BareMetal restarts as a whole. Its boot menu shows.
  Exit code 1 is a computer that did not restart.
```

## BASIC

`HELP NAME` in BASIC shows the same text, and so does `HELPBAS NAME` in DOS.

### BASIC ABS

```text
ABS(n)
  Returns n without its sign.
  PRINT ABS(-3)
```

### BASIC AND

```text
a AND b
  Bitwise AND of two numbers from -32768 to 32767. True is -1, false 0.
  IF A>0 AND B>0 THEN PRINT "BOTH"
  PRINT 12 AND 10
```

### BASIC ASC

```text
ASC(a$)
  Returns the code of the first character of a$.
  PRINT ASC("A")
```

### BASIC ATN

```text
ATN(n)
  Returns the arctangent of n, in radians.
```

### BASIC BIN$

```text
BIN$(n)
  Returns n in binary: 8 digits below 256, else 16. n is -65535 to 65535;
  a negative n is taken mod 65536.
  PRINT BIN$(5)
```

### BASIC CHAIN

```text
CHAIN "name.COM"[,tail$]
  Ends BASIC and runs the program in its place. tail$ is its command line,
  at most 63 characters. The program in memory and its variables are lost.
  A missing file is ?FILE NOT FOUND ERROR, and BASIC goes on.
  LOAD "name" in a program runs another BASIC program.
  CHAIN "C:\sys\HELP.COM","DIR"
```

### BASIC CHAR

```text
CHAR x,y,a$,c
CHAR x,y,code,c
  Draws a$, or CHR$(code), on the bitmap in color c, 8 by 8 pixels a
  character, with the top left of the first one at x,y. The pixels around
  the letters stay. See SCREEN.
  SCREEN 2: CHAR 8,40,"HELLO",15
```

### BASIC CHR$

```text
CHR$(code)
  Returns the character of code, 0 to 255.
  PRINT CHR$(65)
```

### BASIC CIRCLE

```text
CIRCLE x,y,r,c
  Draws a circle of radius r, 0 to 255, around x,y in color c. All of it
  must be on the bitmap. See SCREEN.
  SCREEN 2: CIRCLE 160,120,50,14
```

### BASIC CLEAR

```text
CLEAR
  Clears all variables, arrays and strings, and closes the open files.
```

### BASIC CLOSE

```text
CLOSE lf
  Closes logical file lf. A file that is not open is ignored. If it was the
  input or output, the console takes over.
  CLOSE 1
```

### BASIC CLS

```text
CLS
  Clears the screen and puts the cursor at the top left.
```

### BASIC CMD

```text
CMD lf
  Sends the output of PRINT to logical file lf instead of the screen.
  PRINT# lf ends it.
  CMD 1: LIST
```

### BASIC COLOR

```text
COLOR fg[,bg]
  Sets the text color and the background, 0 to 15 each. Without bg the
  background stays.
  COLOR 1,6
```

### BASIC COMMAND$

```text
COMMAND$
  Returns the command line past the name of the program file, without the
  spaces before it, or "" when there is none. After DOSBASIC GAME.BAS PLAY
  it is "PLAY". It stays the same until BASIC ends. See CHAIN.
  IF COMMAND$="PLAY" THEN PRINT "GO"
```

### BASIC CONT

```text
CONT
  Goes on with the program after STOP, END or a break.
```

### BASIC CONTINUE

```text
CONTINUE
  Starts the next pass of the innermost FOR or DO loop.
  10 FOR I=1 TO 5: IF I=3 THEN CONTINUE
  20 PRINT I: NEXT
```

### BASIC COS

```text
COS(n)
  Returns the cosine of n, n in radians.
```

### BASIC DATA

```text
DATA value[,value...]
  Holds numbers and strings for READ.
  DATA 1,2,"THREE"
```

### BASIC DEEK

```text
DEEK(addr)
  Returns the 16-bit word at addr, low byte first, 0 to 65535.
  PRINT DEEK(2)
```

### BASIC DEF

```text
DEF FN name(x) = expression                         (Program only)
  Defines a function of one number.
  10 DEF FN SQ(X) = X*X
  20 PRINT FN SQ(4)
```

### BASIC DIM

```text
DIM name(size[,size...])[,...]
  Makes arrays. Each index runs from 0 to size. An array used without DIM
  has 0 to 10.
  DIM A(20), N$(5,5)
```

### BASIC DO

```text
DO ... LOOP
  Repeats the lines between DO and LOOP. EXIT leaves the loop. CONTINUE
  starts the next pass.
  10 DO
  20 INPUT A
  30 IF A=0 THEN EXIT
  40 PRINT A*2
  50 LOOP
```

### BASIC DOKE

```text
DOKE addr,n
  Stores n as a 16-bit word at addr, low byte first. n is -65535 to 65535;
  a negative n is taken mod 65536.
```

### BASIC ELSE

```text
ELSE
  Starts the part of a block IF that runs when the condition is false.
  ELSE IF c THEN chains blocks; each block needs its own END IF.
  See IF.
```

### BASIC END

```text
END
  Ends the program. END IF ends a block IF.
```

### BASIC EXIT

```text
EXIT [DO]
  Leaves a DO loop and goes on after its LOOP.
```

### BASIC EXP

```text
EXP(n)
  Returns e to the power n.
```

### BASIC FILES

```text
FILES ["pattern"]
  Lists the names that match pattern, each with its size or <DIR>, then
  their count. * and ? are wildcards. A directory's name lists the names in
  it; no pattern lists the current directory.
  FILES "*.BAS"
```

### BASIC FN

```text
FN name(x)
  Calls a function that DEF FN made. See DEF.
```

### BASIC FOR

```text
FOR var = first TO last [STEP n] ... NEXT [var]
  Runs the lines between FOR and NEXT once for each value of var.
  STEP sets the change after each pass; it is 1 without STEP.
  FOR I=10 TO 1 STEP -1: PRINT I: NEXT
```

### BASIC FRAME

```text
FRAME x1,y1,x2,y2,c
  Draws the edge of a box in color c. x1,y1 is its top left, x2,y2 its
  bottom right. RECT fills a box. See SCREEN.
  SCREEN 2: FRAME 100,50,200,150,7
```

### BASIC FRE

```text
FRE(0)
  Returns the free bytes of memory. Over 32767 it is negative; add 65536.
```

### BASIC GET

```text
GET var[,var...]                                    (Program only)
GET# lf,var[,var...]
  Reads one character from the input, or from logical file lf.
  10 GET K$
```

### BASIC GOSUB

```text
GOSUB line or label
  Runs the subroutine at line or label. RETURN comes back after GOSUB.
  GOSUB 1000
```

### BASIC GOTO

```text
GOTO line or label
  Goes on at line or label.
  GOTO 100
  GOTO MAIN
```

### BASIC HELP

```text
HELP [topic]                                        (Direct only)
  Prints the help on topic, or the topic names, from C:\sys\basic\HELPBAS.HLP.
  The shell command HELPBAS does the same.
  HELP PRINT
```

### BASIC HEX$

```text
HEX$(n)
  Returns n in hex: 2 digits below 256, else 4. n is -65535 to 65535;
  a negative n is taken mod 65536.
  PRINT HEX$(255)
```

### BASIC IF

```text
IF c THEN statements
IF c THEN line or label
IF c THEN ... [ELSE ...] END IF
  Runs the statements, or goes to line or label, when c is true (not 0).
  A line that ends with THEN starts a block IF, which ends at END IF.
  10 IF A=1 THEN
  20   PRINT "ONE"
  30 ELSE
  40   PRINT "OTHER"
  50 END IF
```

### BASIC INPUT

```text
INPUT ["prompt";] var[,var...]                      (Program only)
  Reads values that the user types, separated by commas.
  10 INPUT "NAME";N$
```

### BASIC INPUT#

```text
INPUT# lf,var[,var...]
  Reads values from logical file lf.
  INPUT# 1,A$
```

### BASIC INSTR

```text
INSTR([start,] a$, b$)
  Returns the position of b$ in a$ from start on, or 0.
  PRINT INSTR("HELLO","L")
```

### BASIC INT

```text
INT(n)
  Returns the largest whole number not above n.
  PRINT INT(-2.5)
```

### BASIC JOY

```text
JOY(n)
  Returns the buttons held on game pad n, 1 to 4, added together, or -1
  when there is no such pad.
    1 Right   2 Left     4 Down     8 Up
   16 Start  32 Select  64 Y      128 B
  256 R     512 L     1024 X     2048 A
  10 J=JOY(1): IF J<0 THEN PRINT "NO PAD": END
  20 IF J AND 1 THEN X=X+1
```

### BASIC KEYHELD

```text
KEYHELD(n)
  Returns the keys held down now, added together. KEYHELD(0) gives
    1 Right   2 Left    4 Down    8 Up
   16 Space  32 Enter  64 Esc   128 Ctrl
  Any other n gives
    1 Shift   4 Caps Lock on   64 Alt   128 Ctrl
  10 K=KEYHELD(0): IF K AND 1 THEN X=X+1
  20 IF K AND 64 THEN END
```

### BASIC KILL

```text
KILL "name"
  Deletes the file. Close it first.
  KILL "OLD.BAS"
```

### BASIC LABELS

```text
name:
  A name and a colon at the start of a line make a label. GOTO, GOSUB,
  RUN, RESTORE and ON take the label in place of a line number.
  10 GOSUB SHOW: END
  20 SHOW: PRINT "HI": RETURN
```

### BASIC LCASE$

```text
LCASE$(a$)
  Returns a$ with the letters A to Z made small.
```

### BASIC LEFT$

```text
LEFT$(a$,n)
  Returns the first n characters of a$.
  PRINT LEFT$("HELLO",2)
```

### BASIC LEN

```text
LEN(a$)
  Returns the number of characters in a$.
```

### BASIC LINE

```text
LINE x1,y1,x2,y2,c
  Draws a line from x1,y1 to x2,y2 in color c, both ends included.
  See SCREEN.
  SCREEN 2: LINE 0,239,319,0,5
```

### BASIC LIST

```text
LIST [first][-[last]]
  Lists the program, or the lines from first to last.
  LIST 100-200
```

### BASIC LOAD

```text
LOAD "name"
  Deletes the program, then reads the program text of the file, as if typed.
  In a program, RUN follows. A missing file keeps the program.
  LOAD "HELLO.BAS"
```

### BASIC LOCATE

```text
LOCATE x,y
  Moves the cursor to column x, row y. 0,0 is the top left.
  LOCATE 10,5: PRINT "HERE"
```

### BASIC LOG

```text
LOG(n)
  Returns the natural logarithm of n.
```

### BASIC LOOP

```text
LOOP
  Ends a DO loop. See DO.
```

### BASIC MEMCPYMV

```text
MEMCPYMV ram,addr,len
  Copies len bytes from memory at ram to video memory at addr, 0 to $1FFFF.
  $0400 to $06FF is memory that BASIC does not use.
  MEMCPYMV $0400,$14000,64
```

### BASIC MEMCPYVM

```text
MEMCPYVM addr,ram,len
  Copies len bytes from video memory at addr, 0 to $1FFFF, to memory at ram.
  $0400 to $06FF is memory that BASIC does not use.
  MEMCPYVM $14000,$0400,64
```

### BASIC MID$

```text
MID$(a$,start[,n])
  Returns n characters of a$ from start on, or all of the rest.
  PRINT MID$("HELLO",2,3)
```

### BASIC MOD

```text
a MOD b
  Returns the remainder of a / b, with the sign of a. Both are rounded to
  whole numbers first.
  PRINT 7 MOD 3
```

### BASIC MOUSE

```text
MOUSE n
MOUSE(n)
  MOUSE 1 turns the mouse on, with an arrow in sprite 0. MOUSE 2 turns it on
  with the picture that sprite 0 has. MOUSE 0 turns it off.
  MOUSE(0) is the pointer's x and MOUSE(1) its y, in pixels of the screen.
  MOUSE(2) is the buttons held, added together:
    1 Left   2 Right   4 Middle
  MOUSE(3) is the steps of the wheel since the last MOUSE(3), below 0 when it
  turns away from you.
  Each is -1 while the mouse is off, and when there is no mouse.
  After SCREEN, use MOUSE 1 again: the size of the screen has changed.
  10 SCREEN 2: MOUSE 1
  20 IF MOUSE(0)<0 THEN PRINT "NO MOUSE": END
  30 IF MOUSE(2) AND 1 THEN PSET MOUSE(0),MOUSE(1),14
  40 GOTO 30
```

### BASIC NAME

```text
NAME "old" AS "new"
  Renames a file or a directory, or moves a file to another directory of the
  same drive. A new name that exists gives ?FILE EXISTS ERROR.
  NAME "OLD.BAS" AS "NEW.BAS"
```

### BASIC NEW

```text
NEW
  Deletes the program and its variables.
```

### BASIC NEXT

```text
NEXT [var[,var...]]
  Ends a FOR loop. See FOR.
```

### BASIC NOT

```text
NOT n
  Bitwise NOT of a number from -32768 to 32767. NOT 0 is -1.
```

### BASIC ON

```text
ON n GOTO line[,line...]
ON n GOSUB line[,line...]
  Goes to the nth line of the list. Labels work as well.
  ON K GOTO 100,200,300
```

### BASIC OPEN

```text
OPEN lf,"name"[,mode]
  Opens a file as logical file lf, 1 to 255. Mode 0 reads, 1 writes,
  2 appends. Writing makes the file or empties it.
  OPEN 1,"DATA.TXT",1
```

### BASIC OR

```text
a OR b
  Bitwise OR of two numbers from -32768 to 32767. True is -1, false 0.
```

### BASIC PALETTE

```text
PALETTE n,rgb
  Sets color n, 0 to 255, to rgb: $000 to $FFF, one hex digit each for red,
  green and blue. What has color n on the screen changes at once. Text and
  COLOR use the colors 0 to 15. The colors stay changed after QUIT.
  PALETTE 1,$F80
```

### BASIC PAUSE

```text
PAUSE n
  Waits n+1 jiffies, 1/60 s each. PAUSE 60 waits about a second.
```

### BASIC PEEK

```text
PEEK(addr)
  Returns the byte at addr.
```

### BASIC PI

```text
PI
  The number pi, 3.14159265.
```

### BASIC POINT

```text
POINT(x,y)
  Returns the color of the pixel at x,y. See SCREEN.
  PRINT POINT(10,50)
```

### BASIC POKE

```text
POKE addr,n
  Stores the byte n at addr.
```

### BASIC POS

```text
POS(n)
  POS(0) returns the cursor's column. POS(1) returns its row.
```

### BASIC PRINT

```text
PRINT [items]
  Prints numbers and strings. A ; joins items, a , moves to the next zone
  of 14 columns. A ; or , at the end keeps the cursor on the line.
  PRINT "A=";A
```

### BASIC PRINT#

```text
PRINT# lf[,items]
  Prints to logical file lf.
  PRINT# 1,"LINE"
```

### BASIC PSET

```text
PSET x,y,c
  Sets the pixel at x,y to color c. See SCREEN.
  SCREEN 2: PSET 160,120,1
```

### BASIC QUIT

```text
QUIT [n]
  Ends BASIC and returns to the shell, with exit code n, 0 to 255, or 0.
```

### BASIC READ

```text
READ var[,var...]
  Reads the next values from the DATA lines.
```

### BASIC RECT

```text
RECT x1,y1,x2,y2,c
  Fills a box with color c. x1,y1 is its top left, x2,y2 its bottom right.
  FRAME draws the edge only. See SCREEN.
  SCREEN 2: RECT 100,50,200,150,6
```

### BASIC REM

```text
REM text
  A comment. The rest of the line is skipped.
```

### BASIC RESTORE

```text
RESTORE [line or label]
  Makes READ start again at the first DATA, or at line or label.
```

### BASIC RETURN

```text
RETURN
  Returns from GOSUB.
```

### BASIC RIGHT$

```text
RIGHT$(a$,n)
  Returns the last n characters of a$.
```

### BASIC RND

```text
RND(n)
  RND(1) returns a random number from 0 to below 1. A negative n starts a
  new series.
  PRINT INT(RND(1)*6)+1
```

### BASIC RPT$

```text
RPT$(a$,n)
RPT$(code,n)
  Returns a$, or CHR$(code), n times, n 0 to 255.
  PRINT RPT$("-",40)
```

### BASIC RUN

```text
RUN [line or label]
  Clears the variables and runs the program, from the start or from line.
```

### BASIC SAVE

```text
SAVE "name"
  Writes the program to the file as LIST shows it, with no space before a
  line number. A file of that name is replaced. Ends a program.
  SAVE "HELLO.BAS"
```

### BASIC SCREEN

```text
SCREEN mode
  Shows a screen, and clears its text and its bitmap.
    0  text 80 by 30, no bitmap
    1  text 80 by 30, bitmap 640 by 240, colors 0 to 3
    2  text 40 by 30, bitmap 320 by 240, colors 0 to 15
    3  text 40 by 25, bitmap 320 by 200, colors 0 to 255
  PSET, LINE, FRAME, RECT, CIRCLE and CHAR draw on the bitmap, under the
  text. Pixel 0,0 is the top left. They do not check x, y or the color: keep
  them on the bitmap, and draw on screens 1 to 3 only. A text background
  other than 0 hides the bitmap, so run COLOR 1,0 before SCREEN. On screens
  2 and 3 a line that you type holds 39 characters.
  COLOR 1,0: SCREEN 2
```

### BASIC SGN

```text
SGN(n)
  Returns 1 for a positive n, -1 for a negative n, 0 for 0.
```

### BASIC SHL

```text
SHL(a,n)
  Shifts the 16 bits of a left n places. The result is -32768 to 32767.
  PRINT SHL(1,4)
```

### BASIC SHR

```text
SHR(a,n)
  Shifts the 16 bits of a right n places. Zeros come in at the top.
```

### BASIC SIN

```text
SIN(n)
  Returns the sine of n, n in radians.
```

### BASIC SOUND

```text
SOUND voice,tone,frames[,change[,wave[,volume]]]
  Plays a sound while the program goes on. Voices 0 to 3 play together, one
  sound each.
  tone is the pitch, 0 to 65535: hertz times 2.684, so 1181 is an A, 440 Hz.
  frames is how long, 0 to 255, in 60ths of a second. The last frame is quiet,
  and 0 ends the sound of the voice.
  change is added to the tone in each frame, so the pitch slides.
  wave is 0 pulse, 1 sawtooth, 2 triangle or 3 noise. volume is 0 to 63.
  Without them the tone stays, the wave is 0 and the volume 63.
  SOUND 0,1181,30
  SOUND 1,3400,46,-70,1
SOUND notes$,frames
  Plays a tune on voice 2 while the program goes on, 48 notes at most. A note
  is a letter A to G, or a to g an octave up. C is 523 Hz, and A and B are
  above it.
  frames is how long a note is, and its last frame is quiet.
  SOUND "",0 ends the tune, and so does a sound on voice 2.
  SOUND "CEGEFAcAGBdBc",6
```

### BASIC SPRITE

```text
SPRITE n clause [clause...]
SPRITE CLEAR HIT
  Sets sprite n, 0 to 127, by one or more clauses, in any order:
    ON, OFF        shows it in front of all, hides it
    AT x,y         puts its top left at pixel x,y
    SHAPE s        takes its picture from video address s*32
    XYSIZE w,h     its size, 8, 16, 32 or 64 pixels each
    LOWCOL, HICOL  16 or 256 colors, 4 or 8 bits a pixel
    COLOR c        its palette offset, 0 to 15
    XYFLIP x,y     1 flips it across, down; 0 does not
    ZDEPTH z       0 off, 1 behind the bitmap, 2 behind the text, 3 in front
    MASK m         its collision groups, 0 to 15. See SPRITEHIT.
  SPRITE CLEAR HIT forgets the collisions. C:\source\basic\SPRDEMO.bas is an
  example.
  VMEMSET $14000,$11,32: SPRITE 1 SHAPE $A00 LOWCOL XYSIZE 8,8 AT 300,99 ON
```

### BASIC SPRITEHIT

```text
SPRITEHIT(g)
  Returns -1 if two sprites of collision group g, 0 to 3, have touched since
  the last SPRITE CLEAR HIT, else 0. MASK puts a sprite in groups: add 1 for
  group 0, 2 for group 1, 4 for group 2, 8 for group 3.
  10 IF SPRITEHIT(0) THEN PRINT "HIT": SPRITE CLEAR HIT
```

### BASIC SQR

```text
SQR(n)
  Returns the square root of n.
```

### BASIC ST

```text
ST
  The status of the last file read. 64 means the end of the file.
  IF ST AND 64 THEN CLOSE 1
```

### BASIC STEP

```text
STEP n
  Sets the change of a FOR loop. See FOR.
```

### BASIC STOP

```text
STOP
  Stops the program with BREAK IN line. CONT goes on.
```

### BASIC STR$

```text
STR$(n)
  Returns n as a string.
```

### BASIC SYS

```text
SYS addr
  Calls machine code at addr. RTS returns to BASIC.
```

### BASIC TAB

```text
TAB(n)
  In PRINT, moves to column n.
  PRINT TAB(10);"X"
```

### BASIC TAN

```text
TAN(n)
  Returns the tangent of n, n in radians.
```

### BASIC TEXTAT

```text
TEXTAT x,y,a$[,color]
TEXTAT x,y,code[,color]
  Prints a$, or CHR$(code), at column x, row y, in color if given. The
  cursor stays where it was.
  TEXTAT 0,0,"SCORE",14
```

### BASIC THEN

```text
THEN
  Follows the condition of IF. See IF.
```

### BASIC TO

```text
TO
  Sets the last value of a FOR loop. See FOR.
```

### BASIC UCASE$

```text
UCASE$(a$)
  Returns a$ with the letters a to z made capital.
```

### BASIC VAL

```text
VAL(a$)
  Returns the number in a$, or 0.
  PRINT VAL("12")+1
```

### BASIC VLOAD

```text
VLOAD "name",addr
  Copies the whole file to video memory from addr, 0 to $1FFFF.
  VLOAD "BALL.BIN",$14000
```

### BASIC VMEMSET

```text
VMEMSET addr,n,len
  Fills len bytes of video memory from addr, 0 to $1FFFF, with the byte n.
  VMEMSET $14000,0,64
```

### BASIC VPEEK

```text
VPEEK(addr)
  Returns the byte at addr in video memory, 0 to $1FFFF.
  PRINT VPEEK($10000)
```

### BASIC VPOKE

```text
VPOKE addr,n
  Stores the byte n at addr in video memory, 0 to $1FFFF.
  VPOKE $14000,255
```

### BASIC WAIT

```text
WAIT addr,and[,xor]
  Waits until (PEEK(addr) XOR xor) AND and is not 0.
```

### BASIC XOR

```text
XOR(a,b)
  Bitwise XOR of the 16 bits of a and b. The result is -32768 to 32767.
  PRINT XOR(12,10)
```

## XBASE

`HELP NAME` at the dot shows the same text, and so does `HELPXBASE NAME` in DOS. DB is another name of XBASE.

### XBASE !

```text
! [command line]
  Runs C:\sys\ROMSHELL.COM, the shell, without C:\STARTUP.CMD. ! and RUN are
  the same command.
  Alone, it gives the shell's prompt, and the shell's EXIT comes back to DB.
  With a command line, the shell runs that line, and the script it starts,
  then comes back. The table in use and the current record are kept.
  ! DIR *.DB
```

### XBASE ?

```text
? [expression [, expression ...]]
?? [expression [, expression ...]]
  Prints the values with a space between them, then ends the line. ? alone
  prints an empty line. A logical prints as .T. or .F..
  ?? prints the same with no line end, so what prints next goes on after it.
  ? NAME, AGE * 2
  ?? "Total "
```

### XBASE @

```text
@ row, column [SAY expression] [GET name [PICTURE text]]
@ row, column TO row, column [DOUBLE]
@ row, column PROMPT text
  Puts the cursor at row and column and prints the SAY value there with no
  line end. Row and column count from 0, and are 0 to 255. With neither SAY
  nor GET it blanks the row from column to its end. The line is checked
  whole before the cursor moves.
  GET adds a pending GET for READ and shows it at once: after the SAY value
  and a space, or at row and column. name is a field of the current record,
  else a memory variable that exists. A GET on a field past the last record
  gives Record out of range.
  The width of a GET is the PICTURE's length, else the field's length, the
  text variable's length, 10 or more for a number variable, 1 for a
  logical. A number is right-aligned, and a value is cut to the width. A GET
  must fit on its row.
  At most 32 GETs are pending. Each takes twice its width plus 4 bytes of a
  2048-byte pool. Past either limit @ gives Too many GETs.
  @ ... TO draws a box from the first corner, the top left, to the second,
  the bottom right, as BOX does.
  @ ... PROMPT prints text there and adds it to the prompts MENU TO picks
  from. At most 16 prompts.
  HELPXBASE PICTURE gives the PICTURE characters, HELPXBASE READ the editing.
  @ 2, 0 SAY "Name" GET NAME PICTURE "!XXXXXXXXX"
  @ 1, 10 TO 5, 40 DOUBLE
```

### XBASE ABS

```text
ABS(number)
  number without its sign. ABS(-3) is 3.
```

### XBASE ACCEPT

```text
ACCEPT [prompt] TO name
  Prints prompt, a text, then stores the line typed as text in the memory
  variable name. name is made when it is new.
  ACCEPT "Name? " TO WHO
```

### XBASE APPEND

```text
APPEND [BLANK]
  APPEND adds records. For each it prints "Record n" and asks for each field
  by name. A C or D field takes the answer cut to its length, an N field a
  number expression, an L field T, Y, F or N. A wrong answer prints its
  error and is asked again. An empty answer leaves the field blank.
  An empty answer to the first field ends APPEND, and that record is not
  added.
  APPEND BLANK adds one blank record.
  The last record added is current.
```

### XBASE APPFROM

```text
APPFROM target source
  Adds the records of the table source to the end of the table target. .DB is
  added to a name with no extension. Close both tables first.
  A field takes the field of source with its name. A text is cut to the
  length of the field. A field with no match, or one of another type, stays
  blank. A C field takes any type, as text.
  The deleted records of source are left out.
  A number too long for its field ends the copy. The records before it stay.
  The indexes of target are not changed. Open them and run REINDEX after.
  Trap: give each name in one form. C:\ORDERS and ORDERS are one table.
  APPFROM ORDERS OLDORDER
```

### XBASE ASC

```text
ASC(text)
  The code of the first character of text, 0 for "".
  ? ASC("A")
```

### XBASE AT

```text
AT(part, text)
  The place in text where part starts, from 1. 0 when it is not there, or
  when part is "". The same as INSTR(text, part).
  ? AT("SMI", NAME)
```

### XBASE BOF

```text
BOF()
  .T. when SKIP with a negative count has stopped at the first record of
  the order, and in a table with no records. Else .F.. With no table in use
  it is .F..
```

### XBASE BOX

```text
BOX row, column, width, height [DOUBLE]
  Draws a box of single lines, or double lines with DOUBLE, its top left
  corner at row and column, from 0. The inside is cleared to spaces. width
  and height are at least 2. The box takes the current colors.
  A box that ends in the screen's last column moves the cursor to the next
  row, and on the last row that scrolls the screen.
  BOX 2, 10, 30, 6 DOUBLE
```

### XBASE BROWSE

```text
BROWSE [FIELDS list] [@ row, column TO row, column] [DOUBLE]
       [TITLE expression] [FOOTER expression] [NOEDIT] [FREEZE n] [FIND]
  Shows a page of records, one to a row, from the current record, and picks
  a cell. The clauses come in any order. The record picked at the end is
  current. BROWSE passes over the records SET FILTER and SET DELETED hide.
  With none from the current record on, it starts at the first of the order.
  With none at all, the page has the field names and no rows, only Esc,
  Ctrl+W and a key of ON KEY act, and the place past the last is current at
  the end.
  With no FIELDS it shows the SET FIELDS list, or else the record's number
  and every field. A row starts with * on a deleted record.
  A list is name[:width] ["column name"], apart by commas, at most 32. RECNO()
  as a name shows the record's number there, at least 5 wide. The width cuts
  the values and the column name, and a field wider than it is not edited.
  The quoted text is the column's name. With no width, the column is as wide
  as the longer of the field and the name. The column names of a list fit in
  85 bytes, each its length and 2.
  @ draws a box from the top left corner to the bottom right corner, and
  BROWSE stays inside it. What was under the box comes back at the end. The
  box is at least 5 rows by 19 columns, and does not end at row 29, column
  79. DOUBLE gives it double lines.
  TITLE and FOOTER are centered on the top and bottom lines of the box, or
  on rows 0 and 29 with no box, in place of the table's name and the keys.
  Each fits between the sides of the box.
  NOEDIT changes no record. Enter and Ctrl+Enter end BROWSE as Ctrl+W does,
  and LASTKEY() gives 13. Ctrl+U does nothing.
  FREEZE keeps the first n fields on the screen when the columns move. They
  fit, with a column left for the rest. A field wider than the columns left
  after them is cut and is not edited.
  Up, Down, PgUp and PgDn move through the records. Ctrl+Home and Ctrl+End go
  to the first and last. Left and Ctrl+Left go to the field before. Right,
  Ctrl+Right, Tab and Enter go to the next. Ctrl+W or Esc ends BROWSE.
  Ctrl+Enter edits the picked cell, as a GET with the field's mask. Esc puts
  the old value back. Any other key that leaves the cell writes it, then
  acts. In a cell Left and Right stay in the cell. RECNO() and a field wider
  than its column are not edited. A wrong value shows its error until a key.
  A record that breaks SET VALID beeps and keeps its old value. The page is
  then drawn again.
  Ctrl+U deletes the picked record, or recalls it when it is deleted, and
  writes it.
  An edited or marked record stays on its row until the page is drawn again.
  With FIND, Ctrl+F asks for a text on the names' row. Enter searches from the
  record after the picked one along the order, in the picked field, in either
  case. Any other key that leaves the row cancels. It does not wrap, and Esc
  cannot stop a search. No match beeps, and an empty text finds no match. A
  match on the page moves the pick, and one off it is drawn at the top. On
  RECNO() Ctrl+F does nothing.
  HELP ON gives F1 to F10. HELPXBASE POPUP gives a list to pick a cell's value
  from.
  BROWSE FIELDS RECNO(), NAME:20 "Who", CITY FREEZE 1 FIND
  BROWSE @ 5, 10 TO 20, 70 DOUBLE TITLE "Parts" FOOTER DATE() NOEDIT
```

### XBASE CANCEL

```text
CANCEL
  Ends every command file running. DB goes back to the dot prompt. At the
  prompt CANCEL does nothing.
```

### XBASE CASE

```text
CASE condition
  Starts the lines of a DO CASE that run when condition is the first true
  one. HELPXBASE DOCASE gives DO CASE.
```

### XBASE CENTER

```text
CENTER(text, width)
  text with spaces each side, width characters in all. An odd space goes
  after text. A text of width characters or more comes back whole. width is
  at most 82, else Number out of range.
  ? "[" + CENTER("abc", 8) + "]"
```

### XBASE CHANGING

```text
APPEND  EDIT  REPLACE  DELETE  RECALL  PACK  ZAP
  The commands that add and change records. A change to a record is written
  to the table at once. DELETE only marks a record; PACK removes the marked
  records. ZAP removes every record.
  HELPXBASE name gives each command.
```

### XBASE CHR

```text
CHR(code)
  The character of code, 0 to 255.
  ? CHR(65)
```

### XBASE CLEAR

```text
CLEAR [GETS]
  CLEAR blanks the screen, puts the cursor at row 0, column 0, and drops the
  pending GETs. CLEAR GETS only drops the pending GETs.
```

### XBASE CLOSE

```text
CLOSE
  Closes the table in use in the work area and its indexes, as USE alone
  does. The table in the other work area stays open. The filter and the SET
  FIELDS list are cleared, and the LOCATE ends. With no table in use CLOSE
  does nothing.
```

### XBASE CLS

```text
CLS
  Blanks the screen as CLEAR does, and keeps the pending GETs.
```

### XBASE COLORBG

```text
COLORBG([color])
  COLORBG(color) sets the background color of what prints from now on, 0 to
  15, else Number out of range. It gives the color before. COLORBG() gives
  the background color and sets nothing. HELPXBASE COLORFG gives the colors.
  CLS fills the screen with the color.
  COLORBG(6)
  CLS
```

### XBASE COLORFG

```text
COLORFG([color])
  COLORFG(color) sets the color of the characters printed from now on, 0 to
  15, else Number out of range. It gives the color before. COLORFG() gives
  the color and sets nothing. The color stays after QUIT.
  0 black       4 purple    8 orange      12 gray
  1 white       5 green     9 brown       13 light green
  2 red         6 blue     10 light red   14 light blue
  3 cyan        7 yellow   11 dark gray   15 light gray
  OLD = COLORFG(2)
  ? "Overdue"
  COLORFG(OLD)
```

### XBASE CONTINUE

```text
CONTINUE
  Goes on with the last LOCATE, from the record after the current one in the
  order, over what is left of the LOCATE's scope. Prints "Record n", or "End
  of LOCATE" at the scope's end. Without a LOCATE it gives No LOCATE active.
  USE, CREATE and SELECT end the LOCATE.
```

### XBASE COPY

```text
COPY TO path
  Makes the table path, with .DB added when it has no extension, with the
  fields of the table in use. Copies to it, in the order, each record that
  is not deleted and meets SET FILTER, and prints "n records copied". The
  place past the last record is then current.
  A file of that path is emptied. The table of either work area gives Table
  in use, by any path to it.
  COPY TO OLDPEOPLE
```

### XBASE COUNT

```text
COUNT [scope] [TO name]
  Prints how many records of the scope meet its FOR condition, as "n
  records". The scope is every record when left out. TO stores the count in
  the memory variable name.
  COUNT FOR AGE > 30 TO OLDER
```

### XBASE CREATE

```text
CREATE path
  Makes a new table, path with .DB added when it has no extension. A file of
  that path is emptied. The table of the other work area gives Table in use,
  and the table in use stays.
  CREATE asks for the fields, one a line, as name,type,length,decimals. An
  empty line ends the fields. A table has at most 32 fields. A wrong line
  prints its error and is asked again.
  A name is 1 to 10 letters, digits and _, starting with a letter. Two
  fields of one name give Duplicate field.
  C is text, length 1 to 255. N is a number, length 1 to 10, then the
  decimals, 0 when left out. With decimals the length is at least decimals
  plus 2. L is a logical, typed as name,L. D is a date as text, typed as
  name,D, length 8.
  The new table is in use, with no records. With no fields no table is made.
  When the table cannot be made, no table is in use.
  CREATE PEOPLE
  NAME,C,20
  AGE,N,3
  PAID,L
```

### XBASE DATE

```text
DATE()
  The date of the clock, as text MM/DD/YY.
```

### XBASE DB

```text
DB [file]
  DB is a database at a dot prompt, after dBASE II. XBASE.COM starts it. DB
  file runs the command file file first, as DO does. QUIT ends it.
  DB prints the prompt ". " and runs each line typed. A command word may be
  cut to its first 4 letters or more, as DISP STRU for DISPLAY STRUCTURE.
  Small letters are the same as capitals.
  A table is a .DB file, an index a .NDX file, a command file a .PRG file.
  An error prints its message and stops the command. A command on a table
  with none in use gives No table in use. A line whose first word is no
  command gives Unknown command, unless it is name = value.
  DB keeps its memory variables in a RAM bank of their own. Without a free
  bank DB prints the error and ends.
  HELP [topic] at the prompt runs HELPXBASE. ! runs the shell.
  Ctrl+C does not end DB. A typed line and a GET drop it. WAIT takes it as a
  key, so a command file that loops on a key cannot be ended with it. A
  program DB runs starts with Ctrl+C ending it.
  HELPXBASE alone lists the topics. HELPXBASE name prints a topic. The groups:
  TABLES, MOVING, SHOWING, CHANGING, INDEXES, VARIABLES, SCREENS, PROGRAMS,
  FUNCTIONS, OPERATORS, SCOPE, PICTURE, KEYS, EXPRESSIONS.
  . USE PEOPLE
  . LIST FOR AGE > 30
```

### XBASE DELETE

```text
DELETE [scope]
  Marks each record of the scope that meets its FOR condition deleted, and
  prints "n records deleted". The scope is the current record when left
  out. LIST shows a deleted record with *. RECALL clears the mark, and PACK
  removes the deleted records.
  DELETE FOR AGE < 18
```

### XBASE DELETED

```text
DELETED()
  .T. when the current record is marked deleted. Else .F.. Past the last
  record and with no table in use it is .F..
```

### XBASE DISPLAY

```text
DISPLAY [scope] | DISPLAY STRUCTURE | DISPLAY MEMORY
  DISPLAY scope prints each record of the scope that meets its FOR
  condition, as LIST does. The scope is the current record when left out.
  DISPLAY STRUCTURE prints the table's path, its record count, and each
  field's number, name, type, length, and decimals for an N field. Total is
  the record's length, the delete flag included.
  DISPLAY MEMORY prints each memory variable: its name, its kind C, N or L,
  and its value, a text in quotes. Then it prints the count of variables
  and the bytes free.
  DISP STRU
```

### XBASE DO

```text
DO name [WITH expression [, expression ...]]
DO WHILE condition | DO CASE
  DO name runs the command file name, with .PRG added when it has no
  extension. Its lines run as if typed at the prompt. The end of the file,
  or RETURN, goes back to the caller. Command files nest 8 deep.
  In a command file, a name with no such file runs PROC or PROCEDURE name of
  that file. With neither it prints "Proc not found: NAME" and ends every
  command file.
  WITH gives values, and PARAMETERS in the file or PROC names them.
  DO REPORT WITH "Smith", 30
  DO WHILE runs the lines up to its ENDDO while condition is true. ENDDO
  goes back to the DO WHILE. When condition is false, the lines up to its
  ENDDO are skipped. DO WHILEs and PROCs run 8 deep together, over all the
  files. LOOP goes back to the DO WHILE early, and EXIT leaves the loop.
  condition is a logical; any other value gives Type mismatch.
  At the prompt DO WHILE gives Only in a command file.
  More than 8 files or loops gives Too many DO levels.
  N = 0
  DO WHILE .T.
    N = N + 1
    IF N = 2
      LOOP
    ENDIF
    IF N > 4
      EXIT
    ENDIF
    ? N
  ENDDO
  This prints 1, 3 and 4.
  HELPXBASE DOCASE gives DO CASE.
```

### XBASE DOCASE

```text
DO CASE
  In a command file, runs the lines after the first CASE whose condition is
  true, up to the next CASE, OTHERWISE or ENDCASE, and goes on after the
  ENDCASE. When none is true the lines after OTHERWISE run, or none without
  an OTHERWISE. The conditions after the true one are not evaluated.
  OTHERWISE comes after every CASE, and is typed whole. DO CASEs nest. Lines
  between DO CASE and the first CASE do not run.
  condition is a logical; any other value gives Type mismatch.
  At the prompt DO CASE gives Only in a command file, and CASE, OTHERWISE
  and ENDCASE do nothing.
  DO CASE
  CASE AGE < 13
    ? "Child"
  CASE AGE < 20
    ? "Teen"
  OTHERWISE
    ? "Adult"
  ENDCASE
```

### XBASE EDIT

```text
EDIT
  Prints "Record n", then each field of the current record by name with its
  value, and asks for a new value after ?. An empty answer keeps the value.
  A C or D field takes the answer cut to its length, an N field a number
  expression, an L field T, Y, F or N. A wrong answer prints its error and
  is asked again. Then the record is written.
  EDIT takes no record number; GO to the record first. Past the last record
  EDIT gives Record out of range.
```

### XBASE ELSE

```text
ELSE
  Starts the lines of an IF that run when its condition is false. HELPXBASE IF
  gives IF.
```

### XBASE ENDCASE

```text
ENDCASE
  Ends the lines of a DO CASE. HELPXBASE DOCASE gives DO CASE.
```

### XBASE ENDDO

```text
ENDDO
  Ends the lines of a DO WHILE, and goes back to the innermost DO WHILE
  running. Without one it does nothing. HELPXBASE DO gives DO WHILE.
```

### XBASE ENDIF

```text
ENDIF
  Ends the lines of an IF. HELPXBASE IF gives IF.
```

### XBASE ENDPROC

```text
ENDPROC
  Ends the lines of a PROC, goes back after its GOSUB or DO, and ends the DO
  WHILEs since it. With no GOSUB or DO of a PROC it ends the command file. At
  the prompt it does nothing. HELPXBASE PROC gives PROC.
```

### XBASE EOF

```text
EOF()
  .T. when the place past the last record is current, as after LIST, SKIP
  past the last record, or a FIND with no match. Else .F.. With no table in
  use it is .F..
```

### XBASE EXPRESSIONS

```text
12  -3.5  .5  "text"  'text'  .T. .F. .Y. .N.  field  name  P.name  S.name
  A value is a number, a text or a logical.
  A number is typed in decimal. A text is in " or '. .T. and .Y. are true,
  .F. and .N. false.
  A field name gives the field of the current record: an N field a number,
  0 when blank; an L field a logical, true for T or Y in either case; a C
  or D field text, with its padding spaces. Past the last record a field is
  blank.
  P.name and S.name give a field of the PRIMARY or SECONDARY area's table.
  Any other name is a memory variable. A field hides a memory variable of
  its name. Names are the same in small letters and capitals.
  The texts of one expression hold at most 254 characters, else Text too
  long. At most 16 operators and brackets wait at once, else Syntax error.
  Values of two kinds in one operation give Type mismatch. A name that is
  neither a field nor a variable gives Variable not found.
  HELPXBASE OPERATORS gives the operators, HELPXBASE FUNCTIONS the functions.
```

### XBASE FILE

```text
FILE(path)
  .T. when a file or folder matches path, a text. Else .F..
  ? FILE("PEOPLE.DB")
```

### XBASE FIND

```text
FIND key
  Makes current the first record of the order whose index key starts with
  key. key is the rest of the line, with the quotes around it taken off.
  With no match it prints "No find", and the place past the last record is
  current.
  FIND needs an index as the order. In the record order, or with a key
  longer than the index's key, it gives Invalid data.
  An N field enters the index key rewritten so that it sorts as a number.
  FIND compares key as typed.
  FIND Smith
```

### XBASE FOUND

```text
FOUND()
  .T. when the last FIND, LOCATE or CONTINUE reached a record, else .F..
  FIND Smith
  IF FOUND()
```

### XBASE FUNCTIONS

```text
RECNO RECCOUNT EOF BOF DELETED FOUND DATE TIME LASTKEY INKEY
LEN UPPER LOWER TRIM LTRIM LEFT RIGHT SUBSTR SPACE REPLICATE CENTER CHR ASC
INSTR AT INLIST STR VAL INT ABS MOD ROUND IIF
COLORFG COLORBG FILE REG POPUP MENU
  A function name is typed whole, with its ( right after it, no space
  between. An unknown name gives Unknown function. A wrong number of
  arguments gives Syntax error, and an argument of the wrong kind Type
  mismatch. A count or a place argument is 0 to 255, else Number out of
  range.
  A function alone on a line runs, and its value is dropped: COLORFG(7).
  HELPXBASE name gives each function, without the brackets.
```

### XBASE GET

```text
GET name [PICTURE text]
  Part of @. HELPXBASE @ gives @ ... GET.
```

### XBASE GO

```text
GO n | GO TOP | GO BOTTOM
  GO n makes record n current. n is a number expression, rounded down: the
  record's number in the file, 1 to the record count, else Record out of
  range. GO TOP makes the first record of the order current, GO BOTTOM the
  last; TOP and BOTTOM are not read as variables. GO prints "Record n".
  GO TOP
  GO RECNO() + N
```

### XBASE GOSUB

```text
GOSUB name
  Runs the first PROC name of the command file running, then goes on at the
  next line. The search reads the file from its first line. A name not found
  prints "Proc not found: NAME" and ends every command file. GOSUBs and DO
  WHILEs run 8 deep together, else Too many DO levels. At the prompt it gives
  Only in a command file.
  GOSUB gives no values. DO name WITH does.
  GOSUB OPENDB
```

### XBASE GOTO

```text
GOTO n | GOTO TOP | GOTO BOTTOM
  The same as GO. HELPXBASE GO gives GO.
```

### XBASE HELP

```text
HELP [topic]
  Runs C:\sys\HELPXBASE.COM on topic, then comes back to the prompt. HELP
  alone lists the topics.
  HELP REPLACE
```

### XBASE IF

```text
IF condition
  In a command file, when condition is false, the lines up to this IF's
  ELSE or ENDIF are skipped. When it is true the lines run, and an ELSE
  skips the lines up to its ENDIF. IFs nest. An IF has at most one ELSE.
  condition is a logical; any other value gives Type mismatch.
  At the prompt IF gives Only in a command file, and ELSE and ENDIF do
  nothing.
  IF AGE > 30
    ? "Older"
  ELSE
    ? "Younger"
  ENDIF
```

### XBASE IIF

```text
IIF(condition, a, b)
  a when condition, a logical, is .T., else b. Both are evaluated, so an
  error in either one is an error.
  ? NAME, IIF(AGE >= 18, "adult", "child")
```

### XBASE INDEX

```text
INDEX ON key TO name [UNIQUE]
  Builds the index name, with .NDX added when it has no extension. key is 1
  to 4 field names joined by +. With UNIQUE the index refuses two records
  with one key. UNIQUE is typed whole.
  The open indexes close first. The new index is the only one open, and the
  order. INDEX prints "n records indexed", and the first record of the
  order is current.
  INDEX ON LAST + FIRST TO NAMES
```

### XBASE INDEXES

```text
INDEX  SET INDEX  USE ... INDEX  FIND  REINDEX
  An index orders the records of a table by a key of 1 to 4 fields. The
  order is the first index USE or SET INDEX TO opens, or the index INDEX ON
  builds. With no index open it is the record order. A work area has at
  most 3 open indexes.
  GO TOP, GO BOTTOM, SKIP, FIND and the scopes ALL and NEXT follow the
  order. GO n and RECORD n take the record's number in the file.
  HELPXBASE name gives each of INDEX, SET, USE, FIND and REINDEX.
```

### XBASE INKEY

```text
INKEY()
  The next key typed, as a number, 0 when none is waiting. It does not wait.
  The numbers are those of LASTKEY. INKEY does not change LASTKEY().
  DO WHILE INKEY() = 0
```

### XBASE INLIST

```text
INLIST(list, text)
  .T. when text, without its trailing spaces and in either case, is an item
  of list. The items are apart by ;, and a list that ends in ; has a blank
  item. Two text arguments.
  ? INLIST("N;L;M;H", PRIORITY)
```

### XBASE INPUT

```text
INPUT [prompt] TO name
  Prints prompt, a text, then stores the value of the expression typed in
  the memory variable name: a number, a text in quotes, or a logical. name
  is made when it is new.
  INPUT "Age? " TO AGE
```

### XBASE INSTR

```text
INSTR(text, part)
  The place in text where part starts, from 1. 0 when it is not there, or
  when part is "". Two text arguments.
  ? INSTR(NAME, "SMI") > 0
```

### XBASE INT

```text
INT(number)
  number cut to a whole number toward 0. INT(-2.7) is -2.
```

### XBASE KEYS

```text
The keys of the dot prompt are those of HELP PROMPT in the shell: the arrows,
Home, End, Ins, Del, and Up for the lines before.
READ's keys
  A typed character types over the one at the cursor when the PICTURE's
  character in that place takes it. Else it is ignored.
  Left, Right, Home and End move the cursor. The cursor skips the
  PICTURE's fixed characters.
  Backspace moves left and puts a space. Delete puts a space at the cursor.
  Enter, Tab and Down go to the next GET. At the last GET they end READ and
  store the GETs.
  Up goes to the GET before.
  PgDn and Ctrl+W end READ and store the GETs.
  Esc ends READ and stores none.
  Ctrl+U puts the cursor at the start of the same GET.
```

### XBASE LASTKEY

```text
LASTKEY()
  The last key BROWSE, READ, MENU() or WAIT read, as a number, 0 before the
  first. A character key is its code. Enter is 13, Esc is 27, Ctrl+W is 23,
  Ctrl+C is 3.
```

### XBASE LEFT

```text
LEFT(text, count)
  The first count characters of text, all of it when it is shorter.
  ? LEFT(NAME, 3)
```

### XBASE LEN

```text
LEN(text)
  The number of characters of text. A C field counts its padding spaces.
  ? LEN(TRIM(NAME))
```

### XBASE LIST

```text
LIST [scope]
  Prints each record of the scope that meets its FOR condition: its number,
  * when it is marked deleted, then its fields, a space before each. The
  scope is every record when left out, and leaves the place past the last
  record current.
  LIST FOR AGE > 30
```

### XBASE LOCATE

```text
LOCATE [scope]
  Makes current the first record of the scope that meets its FOR condition,
  and prints "Record n". At the scope's end it prints "End of LOCATE". The
  scope is every record when left out. CONTINUE finds the next record.
  LOCATE FOR CITY = "Boston"
```

### XBASE LOOP

```text
LOOP
  Goes back to the innermost DO WHILE running, as ENDDO does, and skips the
  lines between. Without one it does nothing. To store a variable of this
  name, use STORE. HELPXBASE DO gives DO WHILE.
```

### XBASE LOWER

```text
LOWER(text)
  text with its capitals made small letters.
```

### XBASE LTRIM

```text
LTRIM(text)
  text without its leading spaces.
  ? LTRIM(STR(AGE))
```

### XBASE MACROS

```text
&name
  Before a line runs, each &name of a text memory variable becomes the
  variable's text. A . right after the name goes too. An &name of no text
  variable stays as typed, so ? "R&D" prints R&D. Quoted text is expanded
  too. The text put in is not expanded again.
  An error shows the line expanded. The history keeps it as typed. A line
  past 240 characters gives Text too long and runs nothing.
  Lines an IF, a DO WHILE or a DO CASE skips are not expanded, so a macro
  there that gives IF, ENDIF, DO WHILE, ENDDO, DO CASE or ENDCASE is not
  counted. The condition of a CASE that is tested is expanded.
  STORE "PEOPLE" TO F
  USE &F
  ? "&F..DB"
```

### XBASE MENU

```text
MENU TO name | MENU(row, column, items)
  MENU TO shows the prompts of @ ... PROMPT, one picked at a time, and
  stores in the memory variable name the number of the one picked, from 1
  in the order they were made, or 0 for Esc. With no prompt it stores 0
  and waits for no key. The prompts are then dropped.
  MENU(row, column, items), the function, draws a box of single lines, its
  top left corner at row and column, with the items inside, one a row, and
  gives the number of the item picked, or 0 for Esc. items is a text, the
  items apart by ;, at most 16. The box is as wide as the widest item, and
  stays on the screen. The prompts of @ ... PROMPT are dropped.
  Up and Left go to the one before, Down and Right to the next, around the
  ends. Enter picks the one shown. A key picks the first whose first
  character it is, in either case.
  @ 5, 10 PROMPT "Add"
  @ 6, 10 PROMPT "Quit"
  MENU TO PICK
  ? MENU(2, 30, "Red;Green;Blue")
```

### XBASE MOD

```text
MOD(number, divisor)
  What is left of number after divisor goes into it a whole number of times.
  It has the sign of divisor: MOD(7, 3) is 1 and MOD(-7, 3) is 2. A divisor
  of 0 gives Division by zero.
```

### XBASE MODIFY

```text
MODIFY COMMAND file
  Runs C:\sys\TED.COM on file, with .PRG added when it has no extension.
  The tables, indexes and command files stay open. Each takes one of the
  files the editor can open.
  MODIFY COMMAND REPORT
```

### XBASE MODSTRU

```text
MODSTRU table
  Changes the fields of table and keeps its records. .DB is added to a name
  with no extension. Close the table first.
  Up and Down pick a field. Enter edits it as name,type,length,decimals, the
  form CREATE takes. Ins adds a field above it, and Del removes it. Enter on
  the line past the last field adds one there.
  Ctrl+W saves. It lists the fields that lose data and asks first. Esc quits.
  A field with a new name keeps its data. A text is cut to the new length.
  Any type changed to C becomes text. Another change of type leaves the field
  blank.
  The old table stays as name.BAK. A number too long for its field stops the
  save, and the table stays as it was.
  The indexes are not changed. Open them and run REINDEX after.
  MODSTRU BUGS
```

### XBASE MOVING

```text
GO  GOTO  SKIP  LOCATE  CONTINUE  FIND
  The commands that change the current record. Past the last record is a
  place of its own: EOF() is .T. there, and RECNO() is the record count
  plus 1.
  HELPXBASE name gives each command.
```

### XBASE ON

```text
ON KEY Fn GOSUB name | ON KEY Fn
  Binds F1 to F10 in a BROWSE to PROC name of the command file running the
  BROWSE. name is at most 10 characters, and the BROWSE line is under 256
  bytes. ON KEY Fn alone drops the key, and the last file's end drops every
  key. At the prompt it gives Only in a command file.
  The key writes an open cell, ends the BROWSE and runs the PROC. The PROC's
  ENDPROC runs the BROWSE line again, and the field, the row and what was
  under the box stay as they were. The page stays on the screen while the
  PROC runs, and the return draws it again.
  A PROC that changes the table or the fields, or runs a BROWSE, loses the
  field and the row. A PROC that fails leaves the page on the screen, and
  what was under the box does not come back.
  ON KEY F2 GOSUB FILTERS
  BROWSE
  RETURN
  PROC FILTERS
    SET FILTER TO AGE > 30
    GO TOP
  ENDPROC
```

### XBASE OPERATORS

```text
+ - * / ( ) = # <> < > <= >= .NOT. .AND. .OR.
  + - * / work on numbers. + joins two texts. A - before a value changes
  its sign.
  = # <> < > <= >= compare two numbers or two texts and give a logical. #
  and <> are not equal. Two texts compare over the length of the right one:
  "ABC" = "AB" is .T., "AB" = "ABC" .F.. Logicals do not compare.
  .NOT. .AND. .OR. work on logicals.
  The order, first to last: - before a value, * /, + -, the compares,
  .NOT., .AND., .OR.. Brackets go first.
  A division by 0 gives Division by zero. A number too large gives Number
  out of range.
  ? INSTR(NAME, "SMI") > 0 .AND. AGE >= 21
```

### XBASE OTHERWISE

```text
OTHERWISE
  Starts the lines of a DO CASE that run when no CASE is true. HELPXBASE
  DOCASE gives DO CASE.
```

### XBASE PACK

```text
PACK
  Removes the deleted records and prints "n records left". The first record
  of the order is then current. A PACK that fails prints its error and
  leaves no table in use.
```

### XBASE PARAMETERS

```text
PARAMETERS name [, name ...]
  In a command file or a PROC that DO name WITH runs, puts each value of WITH
  in the memory variable name, in order. It comes before any other DO or
  GOSUB there, and is typed whole.
  The names and the values must be as many, else Wrong number of parameters.
  The variables are as any other: one of that name loses its old value, and
  they stay after the RETURN. A change to one does not change the caller's
  variable. At the prompt it gives Only in a command file.
  DO GREET WITH "Ann", 2
  RETURN
  PROCEDURE GREET
    PARAMETERS WHO, TIMES
    ? "Hello", WHO, TIMES
  RETURN
```

### XBASE PICTURE

```text
PICTURE text
  The mask of a GET. Each character of text is one place of the GET:
  9 takes a digit.
  # takes a digit, a space, + - or a point.
  A takes a letter.
  L takes T, F, Y or N, made a capital.
  X takes any character.
  ! takes any character, a letter made a capital.
  Any other character is fixed: it shows in its place, and the cursor skips
  it. With no PICTURE the mask is all # for a number, L for a logical, all 9
  for a D field, else all X. A D field's value is not checked, so month 45
  is stored.
  @ 5, 0 GET PHONE PICTURE "(999) 999-9999"
```

### XBASE POP

```text
POP
  Takes back the last PUSH: selects its work area and makes its record
  current, and BOF() is as it was. A record past the last of the table now
  in use is the place past the last. POP ends the LOCATE. Without a PUSH
  it gives Stack empty.
```

### XBASE POPUP

```text
POPUP(list, text)
  INLIST, with a list to pick from when it is in SET VALID. text is a text
  field, and list is not the field read last.
  In READ, a value not in the list shows the list under the field's GET when
  the GETs are stored. The box stays on the screen.
  In BROWSE, Ctrl+Enter on the field shows the list, inside the page, whatever
  the value, and the field cannot be typed into. The bar starts on the first
  item.
  Enter or an item's first character puts that item in the field, cut to its
  length, and POPUP is .T.. Esc makes it .F.. Up, Down, Left and Right move.
  Elsewhere POPUP is INLIST.
  SET VALID TO POPUP("open;closed;hold", STATUS)
```

### XBASE PROC

```text
PROC name | PROCEDURE name
  Starts lines that run only by GOSUB name or DO name, up to ENDPROC, RETURN,
  the next PROC or the end of the file. PROCEDURE is the same as PROC.
  A PROC line that the main lines reach skips to the next ENDPROC, or to the
  end of the file without one. So a PROC with no ENDPROC comes after the main
  lines. A PROC is not inside an IF or a DO WHILE. It has no locals.
  PARAMETERS names the values of DO name WITH. At the prompt PROC gives Only
  in a command file.
  GOSUB OPENDB
  RETURN
  PROC OPENDB
    USE PEOPLE
  ENDPROC
```

### XBASE PROCEDURE

```text
PROCEDURE name
  The same as PROC. HELPXBASE PROC gives PROC.
```

### XBASE PROGRAMS

```text
DO IF ELSE ENDIF DO WHILE ENDDO LOOP EXIT DO CASE CASE OTHERWISE ENDCASE
RETURN CANCEL ACCEPT INPUT WAIT MODIFY ! PROC PROCEDURE PARAMETERS ENDPROC
GOSUB ON
  A command file is a text file with the extension .PRG, under 64 KB. DO
  runs it, and MODIFY COMMAND edits it. Its lines run as if typed at the
  prompt.
  A line ends in LF, and a CR is dropped. A line is cut at 240 characters.
  A DO WHILE line, its line end included, is under 256 bytes. A tab reads as
  a space, in quoted text too. A line that starts with * or // is a comment.
  A line that ends in a space and _ joins the next. The _ goes, the space
  stays, and the next line loses its leading spaces. Joined lines count
  together toward both limits, and an error names the last line joined. A
  comment joins too. The prompt has no joining.
  An error in a command file prints "Line n: " and the line, and ends every
  command file.
  HELPXBASE name gives each command.
```

### XBASE PROMPT

```text
PROMPT text
  Part of @. HELPXBASE @ gives @ ... PROMPT, HELPXBASE MENU the picking.
```

### XBASE PUSH

```text
PUSH
  Saves the work area in use, its current record and BOF(). POP gives
  them back. PUSHes nest 4 deep; a fifth gives Stack full.
  The table, its filter and its indexes are not saved.
  PUSH
  SELECT SECONDARY
  POP
```

### XBASE QUIT

```text
QUIT
  Ends every command file, closes the tables of both work areas, and ends
  DB.
```

### XBASE EXIT

```text
EXIT
  Leaves the innermost DO WHILE running, and goes on after its ENDDO. At the
  prompt, and in a command file or a PROC with no DO WHILE of its own, it is
  the same as QUIT. HELPXBASE DO gives DO WHILE.
```

### XBASE READ

```text
READ
  Edits the pending GETs in turn, from the first. HELPXBASE KEYS gives the
  keys. READ with no GETs does nothing.
  READ stores each GET in its field or variable, first to last: a text as
  it is, a number read as a number expression, 0 when blank, a logical true
  for T or Y. A field takes the value as REPLACE does, and the record is
  written.
  A wrong value prints its error. The GETs after it are not stored, and no
  field of the record changes. A record that breaks SET VALID beeps and
  prints Invalid value, and no field of the record changes.
  Then the GETs are dropped, and the cursor goes to column 0 of the row
  after the last GET's row.
```

### XBASE RECALL

```text
RECALL [scope]
  Clears the deleted mark of each record of the scope that meets its FOR
  condition, and prints "n records recalled". The scope is the current
  record when left out. After SET DELETED ON a scope passes over the deleted
  records, so RECALL ALL recalls none.
  RECALL ALL
```

### XBASE RECCOUNT

```text
RECCOUNT()
  The number of records in the table in use, deleted ones included. 0 with
  no table in use.
```

### XBASE RECNO

```text
RECNO()
  The number of the current record. Past the last record it is the record
  count plus 1. With no table in use it is 0.
```

### XBASE REG

```text
REG key TO text | REG(key)
  REG key TO text sets key in the settings store C:\6502DOS.REG to text.
  The text "" removes key.
  REG(key), the function, is the text of key, "" when key is missing.
  REG GREETING TO "Hello"
  ? REG("GREETING")
```

### XBASE REINDEX

```text
REINDEX
  Builds each open index again from the table, and prints "n records
  indexed" for each. The first index is then the order, and the first
  record of the order is current. A build that fails prints its error and
  closes the indexes.
```

### XBASE RELEASE

```text
RELEASE name [, name ...] | RELEASE ALL
  Drops the memory variables named. RELEASE ALL drops them all. A name with
  no variable gives Variable not found.
  RELEASE WHO, AGE
```

### XBASE REPLACE

```text
REPLACE [scope] field WITH value [, field WITH value ...] [scope]
  Sets each field to its value, left to right, in each record of the scope
  that meets its FOR condition, and prints "n records replaced". The scope
  goes before the fields, after them, or both. It is the current record
  when left out. At most 8 fields.
  An N field takes a number at the field's decimals. A number longer than
  the field gives Number out of range. An L field takes a logical, a C or D
  field text cut to the field's length. A value of another kind gives Type
  mismatch, and a name that is no field Field not found.
  A record that fails part way is left unchanged.
  REPLACE ALL PRICE WITH PRICE * 1.1
```

### XBASE REPLICATE

```text
REPLICATE(text, count)
  text count times over. A result past 254 characters gives Text too long.
  ? REPLICATE("-", 40)
```

### XBASE RESTORE

```text
RESTORE SCREEN FROM path
  Puts the cells of a SAVE SCREEN file back on the screen, with .SCR added
  to path when it has no extension. A short file restores the rows it
  holds. The cursor does not move.
  RESTORE SCREEN FROM MAIN
```

### XBASE RETURN

```text
RETURN
  Ends the innermost command file, and its caller goes on. In a PROC it goes
  back after the GOSUB or DO. At the prompt RETURN does nothing.
```

### XBASE RIGHT

```text
RIGHT(text, count)
  The last count characters of text, all of it when it is shorter.
  ? RIGHT(TRIM(NAME), 2)
```

### XBASE ROUND

```text
ROUND(number, decimals)
  number rounded to decimals places, 0 to 9. A number of 2147483648 or more,
  with its decimal point moved decimals places right, gives Number out of
  range.
  ? ROUND(PRICE / 3, 2)
```

### XBASE RUN

```text
RUN [command line]
  The same as !. HELPXBASE ! gives !.
```

### XBASE SAVE

```text
SAVE SCREEN TO path
  Writes the 80 by 30 screen's cells to path, with .SCR added when it has
  no extension: each cell its character then its color, 160 bytes a row,
  with no header. RESTORE SCREEN FROM reads it back.
  SAVE SCREEN TO MAIN
```

### XBASE SAY

```text
SAY expression
  Part of @. HELPXBASE @ gives @ ... SAY.
```

### XBASE SCOPE

```text
ALL | NEXT n | RECORD n  [FOR condition]
  A scope picks the records a command works on. It has at most one of ALL,
  NEXT n and RECORD n, and a FOR condition, in any order.
  ALL is every record, in the order. NEXT n is n records along the order,
  from the current one. RECORD n is record n alone. n is a number
  expression, rounded down. FOR keeps the records where condition, a
  logical, is true.
  FOR with none of ALL, NEXT and RECORD is every record.
  With no scope, LIST, LOCATE, COUNT and SUM take every record, and
  DISPLAY, REPLACE, DELETE and RECALL the current record.
  After ALL the place past the last record is current. After NEXT n the
  scope's last record is, or the place past the last when the order ends
  first.
  RECORD n with n not a record gives Record out of range.
  A field named ALL, NEXT, RECORD, FOR or TO is read as the scope word.
  LIST NEXT 10 FOR PAID
  LIST NEXT N
```

### XBASE SCREENS

```text
@  SAY  GET  PICTURE  READ  PROMPT  MENU  BOX  CLEAR  CLS  SAVE  RESTORE
  @ ... SAY prints at a place on the screen. @ ... GET adds a pending GET,
  and READ edits the pending GETs. @ ... PROMPT and MENU TO, or MENU(),
  pick from a list. BOX and @ ... TO draw a box. CLEAR blanks the screen
  and drops the GETs. SAVE SCREEN and RESTORE SCREEN keep the screen in a
  file. SET REVERSE shows text in reverse video.
  HELPXBASE name gives each, and HELPXBASE KEYS gives READ's keys.
```

### XBASE SELECT

```text
SELECT PRIMARY | SELECT SECONDARY
  Makes that work area the one in use. Each area keeps its table, its
  indexes and its current record. SELECT ends the LOCATE.
  P.name and S.name give a field of the PRIMARY or SECONDARY table from
  either area.
  SELECT SECONDARY
```

### XBASE SET

```text
SET INDEX TO [name [, name ...]]
SET PATH TO [folder [; folder ...]]
SET FILTER TO [condition]
SET VALID TO [condition]
SET REVERSE ON | SET REVERSE OFF
SET DELETED ON | SET DELETED OFF
SET FIELDS TO [list]
  SET INDEX TO closes the open indexes, then opens each name, with .NDX
  added when it has no extension. The first is the order, and the first
  record of the order is current. SET INDEX TO alone leaves the record
  order. An index that fails to open prints its error, and the names after
  it are not opened.
  SET PATH TO gives the folders where USE, the index names and DO look for
  a name not found, when it has no : or \. SET PATH TO alone clears them.
  SET FILTER TO makes GO TOP, GO BOTTOM, SKIP, the scopes and COPY TO pass
  over the records where condition, a logical, is false. The current record
  stays. GO n does not check it. SET FILTER TO alone clears it, and USE and
  CREATE clear it. Each work area keeps its own filter.
  SET VALID TO keeps a condition, a logical, that BROWSE and READ check
  before they write a record. A record that breaks it beeps and is not
  written. REPLACE and APPEND do not check it. It is at most 240 characters,
  for each work area, and is not kept in the table. SET VALID TO alone clears
  it, and USE and CREATE clear it.
  SET REVERSE ON, or SET REV ON, shows what prints after in reverse video.
  SET REVERSE OFF gives the usual colors back.
  SET DELETED ON makes GO TOP, GO BOTTOM, SKIP, the scopes and BROWSE pass
  over deleted records, in both work areas and across USE. GO n, RECORD n
  and FIND do not check it. SET DELETED OFF, the default, ends it.
  SET FIELDS TO adds to the fields BROWSE alone shows, at most 32 for the
  work area. HELP BROWSE gives the list. A bad name adds none. SET FIELDS TO
  alone clears them, and USE, CREATE and CLOSE clear them.
  SET INDEX TO NAMES, CITIES
  SET PATH TO C:\DATA; C:\OLD
  SET FILTER TO AGE > 30
  SET VALID TO INLIST("N;L;M;H", PRIORITY)
  SET DELETED ON
  SET FIELDS TO RECNO(), NAME:20 "Who", CITY
```

### XBASE SHELL

```text
SHELL [command line]
  The same as !. HELPXBASE ! gives !.
```

### XBASE SHOWING

```text
LIST  DISPLAY  BROWSE  ?  COUNT  SUM
  The commands that print records and values.
  HELPXBASE name gives each command.
```

### XBASE SKIP

```text
SKIP [n]
  Moves n records along the order, 1 when n is left out, back when n is
  negative. n is a number expression, rounded down. It stops past the last
  record, or at the first record with BOF() .T.. SKIP prints "Record n".
  SKIP -2
  SKIP N * 2
```

### XBASE SPACE

```text
SPACE(count)
  A text of count spaces.
  ? NAME + SPACE(4) + CITY
```

### XBASE STORE

```text
STORE expression TO name | name = expression
  Puts the value in the memory variable name, made when it is new. A name
  is letters, digits and _, starting with a letter; a longer one is cut to
  10 characters.
  At most 64 variables, else Too many variables. The values share 5888
  bytes, else Out of memory, and a text that does not fit releases name.
  name = expression with a space after name runs the command when name is
  a command word or its first 4 letters or more. STORE has no such limit.
  STORE "Smith" TO WHO
```

### XBASE STR

```text
STR(number [, length [, decimals]])
  number as text, at decimals places, right-aligned in length characters.
  length is 10 and decimals 0 when left out. A number longer than length
  comes back whole. length is at most 82 and decimals at most 9, else
  Number out of range.
  ? STR(PRICE, 8, 2)
```

### XBASE SUBSTR

```text
SUBSTR(text, start [, count])
  count characters of text from start, the first character 1. With no
  count it is the rest of text. start is 1 to 255; 0 gives Number out of
  range.
  ? SUBSTR(NAME, 1, 3)
```

### XBASE SUM

```text
SUM expression [, expression ...] [scope] [TO name [, name ...]]
  Adds up each number expression over the records of the scope that meet
  its FOR condition. Prints "n records summed", then each sum on a line.
  At most 8 expressions. The scope is every record when left out. TO stores
  the sums in order, one name for each.
  SUM PRICE, PRICE * QTY FOR PAID TO TOTAL, VALUE
```

### XBASE TABLES

```text
USE  CLOSE  CREATE  DISPLAY STRUCTURE  SELECT  PUSH  POP  COPY  SET
  A table is a .DB file of records, each of the same fields. A field is C
  text, N a number, L a logical or D a date as text.
  DB has two work areas, PRIMARY and SECONDARY, each with a table of its
  own. A command works on the area in use. PUSH and POP save and take back
  the area in use and its record.
  HELPXBASE name gives each of USE, CLOSE, CREATE, DISPLAY, SELECT, PUSH, POP,
  COPY and SET.
```

### XBASE TIME

```text
TIME()
  The time of the clock as text, HH:MM:SS.
```

### XBASE TRIM

```text
TRIM(text)
  text without its trailing spaces.
  ? TRIM(FIRST) + " " + LAST
```

### XBASE UPPER

```text
UPPER(text)
  text in capitals.
```

### XBASE USE

```text
USE [path [INDEX name [, name ...]]]
  Closes the table in use in the work area, then opens path, with .DB added
  when it has no extension, and each index name, with .NDX added. The first
  index is the order, and the first record of the order is current. An
  index that fails to open prints its error, and the names after it are
  not opened. USE alone only closes the table. USE ends the LOCATE.
  The table of the other work area gives Table in use, and no table is in use.
  USE PEOPLE INDEX NAMES
```

### XBASE VAL

```text
VAL(text)
  The number text starts with, 0 when it starts with none.
```

### XBASE VARIABLES

```text
STORE  name = value  RELEASE  DISPLAY MEMORY  ACCEPT  INPUT  WAIT  &name
  A memory variable holds a number, a text or a logical. It is made when a
  value is first stored in it. COUNT TO and SUM TO store in variables too.
  A variable keeps its value until RELEASE or QUIT.
  HELPXBASE name gives each of STORE, RELEASE, DISPLAY, ACCEPT, INPUT and
  WAIT. HELPXBASE MACROS gives &name.
```

### XBASE WAIT

```text
WAIT [TO name]
  Prints WAITING and waits for a key. TO stores the key in the memory
  variable name as a text of 1 character, or "" for an extended key.
```

### XBASE ZAP

```text
ZAP
  Removes every record of the table in use, and prints "0 records left".
  It asks nothing first. The open indexes are built again, empty.
```
