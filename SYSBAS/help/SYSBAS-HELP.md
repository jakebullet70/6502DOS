# Getting started

## What SysBAS is

SysBAS is a small compiled BASIC for the system programs and utilities of
6502DOS. 6502DOS is a replacement ROM operating system for the Commander X16,
modelled on MS-DOS 2.0. pysyb, the compiler, runs on the PC. It turns one source
file into a 65C02 program that calls the 6502DOS API.

See [[Using this help]], [[Types]] and [[Compiling]].

## Using this help

On the X16, HELPSYSBAS name prints a topic, and HELPSYSBAS alone lists the
names. HELPSYSBAS START, LANGUAGE, COMMANDS, LIBRARIES and COMPILER each list
the topics of one chapter. A long topic goes through MORE:

```
HELPSYSBAS STRINGS | MORE
```

The source of the help is SYSBAS/help/SYSBAS-HELP.md. tools/build.py makes
C:\sys\sysbas\HELPSYSBAS.HLP from it with tools/sybhelp.py, which holds the
names of the topics.

help/MKHELP.PY builds the pages of a second viewer. Each ## topic becomes one
.HLP file in help/HELP-TXT, and the index is help/HELP-TXT/UXC.HELP.IDX. Each
program in samples/ gets a row under EXAMPLE PROGRAMS at the end of the index.

Edit the markdown, then run, from the SYSBAS folder:

```
python help/MKHELP.PY
```

MKHELP.PY and sybhelp.py stop on a cross reference to a missing topic, on a code
line over 76 columns, and on any character outside printable ASCII.

# The language

## Types

A number takes its type from AS. A string takes the $ mark or AS STRING.

```
DIM B AS BYTE, W AS WORD, N AS INT, U AS UBYTE
VAR T AS STRING * 20
B = -5
PRINT B / 2
```

This prints -2.

### The types

- BYTE is -128 to 127, 1 byte.
- UBYTE is 0 to 255, 1 byte.
- WORD is -32768 to 32767, 2 bytes, low byte first. INT is a second name for
  it.
- UWORD is 0 to 65535, 2 bytes, low byte first. UINT is a second name for it.
- LONG is -2147483648 to 2147483647, 4 bytes, low byte first.
- ULONG is 0 to 4294967295, 4 bytes, low byte first.
- STRING is text of up to 255 characters. A STRING needs a size.
- An array, a parameter, a FUNCTION result and a TYPE field take every number
  type: FUNCTION HALF(N AS WORD) AS WORD, DIM A(3) AS LONG.
- A number with no AS stops the compile with MISSING AS: name, so DIM B gives
  MISSING AS: B. The same holds for a CONST, a parameter and the result of a
  FUNCTION. In a DIM, one AS can type several names. See [[Declarations]].

### Signed numbers

BYTE and WORD are signed. UBYTE and UWORD are unsigned.

- An operator is signed when either side is signed. A negative constant, such
  as -1, is signed.
- A signed side with a UBYTE, or with a constant from 128 to 255, on the other
  side works at WORD width. With a UBYTE U of 200 and a BYTE B of -5, U > B is
  true and U + B is 195.
- <, <=, > and >= are signed when a side is signed. = and <> compare the bits.
- / rounds toward 0, and MOD has the sign of the left side: -7 / 2 is -3, and
  -7 MOD 2 is -1.
- >> on a signed left side keeps the sign: -1000 >> 2 is -250. << is the same
  for signed and unsigned.
- Unary minus gives a signed value: a BYTE for a BYTE, a LONG for a LONG or
  ULONG, else a WORD. With a UWORD M of 7, -M is -7.
- An operator on two BYTEs is a BYTE operator: with a BYTE C of -128, C - 1 is
  127.
- A BYTE stored in a WORD keeps its sign: W = B gives -5.
- PRINT and STR$ show a signed value with a minus sign: PRINT -1 prints -1. An
  unsigned value has no sign: a UWORD of 65535 prints 65535.
- INPUT and VAL read a leading minus. See [[Strings]].

### LONG and ULONG

LONG and ULONG are 32 bits. LONG is signed and ULONG is unsigned.

```
DIM L AS LONG, W AS WORD
L = 100000
PRINT L * 3; -L / 7; -L MOD 7
L = 1000000
W = L
PRINT W
```

This prints 300000 -14285 -5, then 16960.

- An operator with a LONG or ULONG side works at 32 bits. The other side is
  widened, with its sign when it is signed. It is signed when either side is
  signed, as for BYTE and WORD.
- + - * / MOD, the compares, AND, OR, XOR, <<, >>, unary minus and NOT work at
  32 bits. >> on a signed left side keeps the sign.
- A LONG stored in a BYTE or WORD keeps its low bits: W = L above gives 16960.
  A BYTE or WORD stored in a LONG is widened, with its sign when it is signed.
- PRINT shows a LONG as it shows a WORD. STR$ gives its digits: STR$(-L) above
  is "-1000000".
- INPUT reads a LONG or ULONG variable in 32 bits, with a leading minus. VAL
  gives a 16-bit value. LVAL reads a string in 32 bits.

### LONG constants and limits

- A number literal goes up to 4294967295, in decimal, $hex or %binary. A
  bigger one stops the compile with OVERFLOW.
- A literal over 65535 is a LONG. A negative constant under -32768, such as
  -70000, is a LONG.
- Constants fold at 32 bits when a side is a LONG, and wrap at 32 bits:
  4294967295 + 1 is 0, and 70000 * 70000 is 605032704. Two constants that are
  not LONG fold at 16 bits.
- x + 0, x - 0, x OR 0 and x XOR 0 compile as x when the 0 is no wider than x,
  is not a LONG, and is signed only when x is.
- A LONG constant where the compiler needs 16 bits stops the compile with
  NUMBER TOO BIG: an array size, a DIM ... AT, PEEK or POKE address, an ENUM
  value, a REPEAT count, an ASM operand.
- A FOR counter that is a LONG or ULONG stops the compile with A FOR COUNTER
  IS A BYTE OR A WORD.
- + -, the compares and the bit operators are inline code. * / MOD, the
  shifts, PRINT, STR$ and INPUT call run-time routines, linked only when used.
- An unsigned / or MOD by a constant power of 2 compiles as >> or AND: N / 256
  is N >> 8, and N MOD 256 is N AND 255. It links no divide routine.
  A program that uses a LONG gets 32 more bytes for the expression stack.

### The $ mark

- A $ after a name makes it a STRING: DIM L$ * 80. AS STRING is the same.
- A $ and AS on one name stop the compile with A MARK AND AS.
- % is not a mark. A % right after a name stops the compile with % IS NOT A
  MARK: USE AS UWORD. %1010 is a binary number.
- ! is not a mark. DIM A! AS UBYTE stops the compile with SYNTAX ERROR.

### Names

A name is a letter, then letters, digits and _, 16 at most, then a $ for a
string. The $ is part of the name: S and S$ are two names. A name declared with
AS has no mark, so after VAR T AS STRING * 20 the name is T. Upper and lower
case are the same, so my_count and MY_COUNT are one name. A dot joins the parts
of a qualified name: GFX.COLOR is COLOR in namespace GFX. A reserved word with
a $ is reserved too: PRINT$ is not a name.

See [[Declarations]], [[Strings]], [[Namespaces]].

## Operators

Operators join values into an expression. Brackets go first, then the operators
in this order. Operators on one line of the list have the same rank and run from
left to right.

```
-x                      minus
*   /   MOD
+   -
<<  >>                  shift left, shift right
=   <>  <  <=  >  >=
NOT
AND
OR  XOR
```

```
PRINT 2 + 3 * 4; (2 + 3) * 4
PRINT 1 << 2 + 1
PRINT NOT 3 = 4
PRINT 3 > 2; 2 > 3
```

This prints 14  20, then 8, then 1, then 1  0. The second line shifts by 3, and
the third is NOT (3 = 4).

- A compare gives 1 when it is true and 0 when it is not.
- NOT x is 1 when x is 0, and 0 for any other x. It does not flip the
  bits. x XOR $FF does that for a UBYTE, and x XOR $FFFF for a UWORD.
- AND, OR and XOR work on each bit: 6 AND 3 is 2, 6 OR 3 is 7 and 6 XOR 3 is 5.
- / drops the remainder, and MOD gives it: 7 / 2 is 3, and 7 MOD 2 is 1.
- x << n and x >> n move the bits of x by n places.
- + joins two strings, and the six compares work on two strings. See
  [[Strings]].
- There is no operator for powers, and no += or -=.

### Width of a result

A result is as wide as the wider of the two sides, and a shift as wide as its
left side. What does not fit is lost, with no error. A bigger variable on the
left of the = does not change that.

```
DIM A AS UBYTE, B AS UBYTE, W AS UWORD
A = 200
B = 100
W = A + B
PRINT W
W = A
W = W + B
PRINT W
```

This prints 44, then 300. A + B is a UBYTE and wraps at 256. W + B is a UWORD.

- A UBYTE wraps at 256, a WORD or UWORD at 65536, and a LONG or ULONG at 32
  bits.
- A constant over 255 is as wide as a WORD: with the A above, A + 300 is 500 and
  A + 100 is 44.
- Two constants are worked out by the compiler at 16 bits or more: 200 + 100 is
  300.
- With the A above, A * 2 is 144 and A << 4 is 128.
- For signed numbers and LONG see [[Types]].

### AND and OR as tests

AND and OR work on bits in a condition too.

```
DIM A AS UBYTE, B AS UBYTE
A = 3
B = 4
IF A AND B THEN PRINT "NOT PRINTED"
IF A = 3 AND B THEN PRINT "NOT PRINTED"
IF A <> 0 AND B <> 0 THEN PRINT "BOTH"
```

- 3 AND 4 is 0, so the first test is false. In the second, A = 3 gives 1, and 1
  AND 4 is 0.
- To test two values for not 0, compare each with 0, as in the last line.

### Errors with operators

- TYPE MISMATCH: a string and a number in one operator, or a string in an
  operator other than + and the compares.
- DIVISION BY ZERO: / or MOD by a constant 0 stops the compile. By a variable
  that is 0, it stops the program. See [[Errors]].
- EXPRESSION TOO COMPLEX: more than 32 operators and brackets wait for their
  right side, or more than 16 values wait on the expression stack. Put a part of
  the expression in a variable first.

See [[Types]], [[Strings]], [[Control]].

## Declarations

DIM and VAR mean the same thing. Every variable must be declared.

One AS can type several names. A name with no AS takes the type of the next AS
in its DIM.

```
DIM X, Y AS UWORD, COUNT AS UBYTE
X = 300
Y = X + 5
COUNT = 2
PRINT Y * COUNT
```

This prints 610. X and Y are UWORDs, and COUNT is a UBYTE.

- Arrays and records share an AS too: DIM B(10), I AS UBYTE.
- A $ name in the list is a string, with its own size:
  DIM A, S$ * 20, B AS UWORD makes A and B UWORDs.
- A name with no AS after it stops the compile with MISSING AS: name. DIM A AS
  UBYTE, B gives MISSING AS: B.
- A variable with AT does not share its AS. DIM A, B AS UBYTE AT $030F gives
  MISSING AS: A.
- Strings do not share a size. DIM A, B AS STRING * 20 gives NO SIZE FOR A.
- Each CONST, parameter and TYPE field needs its own AS.

### DIM ... AT

DIM name AS type AT address puts a number variable at a fixed address.
The variable takes no space in the program.

```
DIM REG_A AS UBYTE AT $030C, REG_P AS UBYTE AT $030F
REG_P = 0
REG_A = 65
SYS $FFD2                    ' CHROUT prints A
IF REG_P AND 1 THEN PRINT "CARRY"
```

- The address is a constant expression: DIM H AS UBYTE AT $0400 + 1.
- A WORD or UWORD takes the address and the next byte, low byte first. A LONG
  or ULONG takes 4 bytes.
- The variable works wherever a variable does: in expressions, as the target
  of =, as a FOR counter, in INPUT and as a BIND target.
- Each read or write is one load or store: 3 bytes, or 2 at an address below
  256. REG_P = 5 is LDA #5, STA $030F.
- AT ZP takes free bytes of the zero page, $50 to $7F, 48 in all:
  DIM I AS UBYTE AT ZP. The code for it is smaller and faster.
  - It passes over the bytes of each DIM ... AT above it. It does not know
    what ASM and POKE use.
  - Its value at the start is not known. Store one first.
  - A local of a SUB can have it. No other variable shares its bytes.
- AddrOf(name) is the address. In ASM it is two bytes.
- Two variables may share an address: DIM P AS UWORD AT $0400, L AS UBYTE AT
  $0400.
- The address is not checked against the program's own memory.
- An address that is not a constant stops the compile with ADDRESS NOT A
  CONSTANT.
- An array or a string with AT stops the compile with NOT YET: AN ARRAY OR A
  STRING AT AN ADDRESS.
- An AT ZP with no room left stops the compile with ZERO PAGE FULL.

See [[Types]], [[SYS]], [[Pointers]].

## CONST

CONST name AS type = value makes a named constant. The type is BYTE, UBYTE,
WORD, UWORD, LONG, ULONG or STRING.
Several go on one line, separated by commas. The value is a constant
expression.

```
CONST MAX_LEN AS UBYTE = 80
CONST ROWS AS UBYTE = 2 * 30, COLS AS UBYTE = MAX_LEN + 1
CONST BASE AS UWORD = $9F20
CONST BIG AS UWORD = 1000
PRINT MAX_LEN; ROWS; COLS; BASE; BIG
```

This prints 80  60  81  40736  1000.

- A number CONST with no AS stops the compile with MISSING AS: name.
- The value must fit the type: CONST LOW AS BYTE = -100 is fine.
- A value over the type's range stops the compile with TOO BIG FOR A BYTE:
  name, TOO BIG FOR A WORD: name or TOO BIG FOR A LONG: name. A WORD takes at
  most 32767, a UWORD 65535, a LONG 2147483647 and a ULONG 4294967295.
- CONST BIG AS LONG = -70000 and CONST HUGE AS ULONG = 4000000000 are valid.
- A value under the type's range stops the compile with TOO SMALL: name, as
  CONST N AS UBYTE = -1 does.
- A record type stops the compile with A CONST IS A NUMBER OR A STRING.
- A value that is not a constant stops the compile with VALUE NOT A CONSTANT.
- A constant belongs to the SUB or namespace it is in. BIND can name it.
- A number constant is used like a number. It takes no RAM and no space in
  the PRG.
- An assignment to a constant stops the compile with NOT A VARIABLE: name.

### String CONSTs

A CONST whose name ends in $, or a CONST AS STRING, is a string. Its value is
string literals, CHR$(n) and other string CONSTs, joined by +.

```
NAMESPACE CONS
  CONST CSI$ = CHR$(27) + "["
END NAMESPACE
CONST SGR_REVERSE$ = CONS.CSI$ + "7m", SGR_NORMAL$ = CONS.CSI$ + "0m"
PRINT SGR_REVERSE$; "NOTE"; SGR_NORMAL$; LEN(SGR_REVERSE$)
```

- A string CONST needs no AS. AS STRING takes no size: CONST STAR AS STRING =
  "*".
- n in CHR$(n) is a constant expression, and may use a number CONST. The
  character is the low byte of n.
- A literal may be an escaped string: CONST REVERSE$ = !"\27[7m". See
  [[Escaped strings]].
- A literal may hold tags: CONST REVERSE$ = "{REVERSE}". See [[Tags]].
- A string CONST of a namespace is named in full: CONS.CSI$.
- A use is a string literal of the text. LEN and ASC of a string CONST are
  worked out by the compiler, as for a literal.
- The text is up to 255 characters. A longer one stops the compile with TOO BIG
  FOR A STRING: name.
- The texts of all string CONSTs take up to 2048 bytes together. More stops the
  compile with TOO MANY CONST STRINGS.
- A number or a number CONST in the value stops the compile with TYPE MISMATCH.
- A variable, a function other than CHR$, or CHR$ of a value that is not a
  constant stops the compile with VALUE NOT A CONSTANT.

See [[Types]], [[Namespaces]], [[BIND]], [[Strings]].

## ENUM

ENUM name ... END ENUM makes a set of named constants, the members. ENDENUM is
the same as END ENUM. A line holds one member, or several separated by commas.

```
ENUM STATE
  READY, RUNNING
  BLOCKED = 10
  DONE             ' 11
  LAST = DONE + 5
END ENUM
PRINT STATE.READY; STATE.RUNNING; STATE.BLOCKED; STATE.DONE; STATE.LAST
```

This prints 0  1  10  11  16.

- Members number from 0. NAME = value sets a member's number, and the members
  after it count on by 1. The value is a constant expression, and can use an
  earlier member bare and any CONST.
- Inside the ENUM a member is used bare, in a value only. Outside it is
  qualified: STATE.READY. An ENUM MODE in namespace GFX gives GFX.MODE.TEXT.
- The members are UBYTE when every value is 0 to 255. When one passes 255, the
  ENUM and every member are UWORD.
- A member is a constant. It takes no RAM and no space in the PRG.
- A member name takes no mark. A $ is a syntax error. A % stops the compile
  with % IS NOT A MARK: USE AS UWORD.
- An ENUM may be in a namespace or a SUB.
- Errors: ENUM WITHOUT END ENUM at the ENUM's line when the source ends inside
  it, END ENUM WITHOUT ENUM, TOO BIG FOR A WORD: name for a count past 65535,
  VALUE NOT A CONSTANT.

AS ENUM.name gives a parameter, a FUNCTION result, a variable or a field the
type of the ENUM's members.

```
SUB SHOW(S AS ENUM.STATE)
  PRINT S
END SUB
SHOW(STATE.BLOCKED)
DIM M AS ENUM.GFX.MODE
```

- Outside the ENUM's namespace the name is qualified: ENUM.GFX.MODE.
- A constant passed to such a parameter must be a member of that ENUM, or the
  compile stops with NOT A MEMBER OF name. A variable passes unchecked. The
  check is made by the compiler and takes no space in the PRG.
- In an argument to such a parameter, a name without a dot is first looked for
  among the ENUM's members: SHOW(BLOCKED) passes STATE.BLOCKED. A member found
  this way hides a variable of the same name in that argument.
- A parameter can name an ENUM declared above its SUB, outside a SUB body.
- Errors: USE AS ENUM.name for an ENUM's name after AS without ENUM., NOT AN
  ENUM: name, TOO BIG FOR A PARAMETER: name when a member of an ENUM that a
  parameter or a FUNCTION result uses passes 255.

See [[CONST]], [[Namespaces]], [[Types]].

## Arrays

DIM name(count) AS type makes an array of count elements, numbered 0 to
count - 1. The type is any number type.

```
DIM B(10) AS UBYTE, W(5) AS UWORD
B(0) = 7
W(4) = B(0) * 1000
PRINT W(4)
```

- The count is a constant, 1 or more. It may be a constant expression, such as
  2 * 8. A LONG count stops the compile with NUMBER TOO BIG.
- Every element of a main program array is 0 when the program starts.
- An index is any number expression. A negative index is out of range.
- A constant index out of range stops the compile with BAD SUBSCRIPT.
- An index out of range at run time stops the program with ?BAD SUBSCRIPT
  ERROR AT $addr. ERRORS OFF leaves out this check.
- AddrOf(B) is the address of element 0. ContentsAt(AddrOf(B) + 2) reads
  B(2).
- An array DIMed in a SUB is a local of the SUB. Its elements start undefined
  and do not keep their values between calls.
- Arrays sit in memory after the program and take no space in the PRG file.

See [[Declarations]], [[ERRORS ON and OFF]], [[Pointers]], [[Subroutines]].

## Comments

A line is a comment when its first word, after any spaces, is REM, ', ;, ## or
//. The compiler skips the whole line.

```
REM THE WHOLE LINE
' THE WHOLE LINE
; THE WHOLE LINE
## THE WHOLE LINE
// THE WHOLE LINE
```

Only REM and ' can follow a statement. The comment runs to the end of the line.

```
X = 1 ' THE REST OF THE LINE
X = 1 REM THE REST OF THE LINE
```

- ; is a comment only at the start of a line, so PRINT A; B is a PRINT.
- ## is a comment and #DEFINE is not: a directive has one #.
- Inside a string none of these starts a comment.

There is no character literal. Write ASC("A"), and the compiler folds it to 65.

## Line continuation

A _ at the end of a line joins the next line to it. The compiler reads the
lines as one.

```
DIM A AS UBYTE, _
    B AS UWORD
B = 1000 + _
    234
IF B > 1000 THEN _
  PRINT "BIG"
```

- The _ is the last character of the line other than spaces and tabs, and a
  space or a tab comes right before it. PRINT C_ ends in a name and joins
  nothing.
- The joined line is the text before the _, then the next line. Several lines
  in a row can join.
- A _ inside a string, after ' or REM, or on a comment line does not join.
- An error in a joined line reports the number of its first line.
- The compile stops with NO LINE AFTER _ when a _ is on the last line of the
  source.
- A joined line over 254 characters stops the compile with LINE TOO LONG.

See [[Comments]].

## Strings

DIM name$ * size makes a string of up to size characters, 1 to 255. The form
name AS STRING * size does the same. A string must have a size.

```
DIM L$ * 80, N AS STRING * 20
N = "ADA"
L$ = "HELLO, " + N
PRINT L$; LEN(L$)
IF L$ <> "" THEN PRINT MID$(L$, 1, 5)
```

- A main program string is empty when the program starts. A string DIMed in a
  SUB is set empty each time its DIM line runs.
- An assignment cuts the text at the string's size.
- + joins two strings. A joined string is cut at 255 characters.
- The six compares work on strings. The first character that differs decides,
  by its code. When one string starts with the other, the longer one is
  greater.
- A string and a number in one operator stop the compile with TYPE MISMATCH.
- A string holds any byte, 0 included.
- @L$ is the address of the string's block: the size byte, the length byte,
  then the characters.
- Strings sit in memory after the program, as arrays do, and take no space in
  the PRG file.

The functions:

- LEN(s) is the length, a UBYTE.
- ASC(s) is the code of the first character, or 0 when s is empty.
- CHR$(n) is the one character with code n.
- STR$(n) is n in decimal, with a space or a minus sign in front: STR$(5) is
  " 5" and STR$(-3) is "-3".
- VAL(s) is the number s starts with. Spaces and a + before it are skipped. A -
  right before the digits gives the bits of the negative number: PRINT
  VAL("-42") prints 65494, and X = VAL("-42") with X AS INT gives -42.
  VAL("12AB") is 12, and VAL("ABC") is 0. VAL gives a 16-bit value, also when
  it is stored in a LONG.
- LVAL(s) is the number s starts with, read in 32 bits, as a ULONG. Stored in
  a LONG it is the signed value: L = LVAL("-1234567") with L AS LONG gives
  -1234567, and PRINT LVAL("3000000000") prints 3000000000. LVAL is a reserved
  word.
- MID$(s, start, count) is count characters of s from position start. The
  first position is 1, and 0 is the same as 1. Without count, it is the rest of
  s. A start past the end gives "".
- LEFT$(s, count) is the first count characters of s, and RIGHT$(s, count) the
  last count. A count past the length of s gives all of s: LEFT$("HELLO", 9) is
  "HELLO", and RIGHT$("HELLO", 3) is "LLO". Both are reserved words.
- STR.name is the same function as name: STR.MID$ is MID$. STR.SYI in the
  6502DOS library binds them in NAMESPACE STR.
- STR.PADL(s, width) is s with spaces in front, width characters in all, and
  STR.PADR(s, width) is s with spaces after it: STR.PADL("7", 3) is "  7".
  STR.PADC(s, width) is s centered, the odd space after it. A text of width
  characters or more comes back whole. Width and the length of s are at most
  82. All three are in STR.SYI.
- INSTR(s, find, start) is the position of the first find in s at or after
  position start, a UBYTE. It is 0 when there is none, or when find is empty.
  Without start, the search starts at 1, and 0 is the same as 1.
- UCASE$(s) is s with a to z made A to Z, and LCASE$(s) is s with A to Z made a
  to z. Other characters stay as they are: UCASE$("dir a1") is "DIR A1". Both
  are reserved words.
- TRIM$(s) is s without the spaces at its start and its end. LTRIM$(s) drops
  only the spaces at the start, and RTRIM$(s) only the spaces at the end:
  TRIM$("  AB C ") is "AB C", LTRIM$(" 5") is "5", and RTRIM$("ADA   ") is
  "ADA". Only the space, code 32, is trimmed. All three are reserved words.

LEN, ASC, UCASE$, LCASE$, TRIM$, LTRIM$ and RTRIM$ of a literal, and CHR$ and STR$ of a constant, are
worked out by the compiler.

A SUB takes a STRING parameter with no size: SUB SHOW(T$). The SUB works on the
caller's string, so an assignment to T$ changes it. A literal argument is
copied first, so the SUB cannot change the literal. The literal "" is not
copied: its size is 0, so an assignment to the parameter stores no character.
A parameter T$ AS CONST takes a literal with no copy. See [[Subroutines]].

Not yet: string arrays, a start value.

See [[Types]], [[Subroutines]], [[Including files]], [[Escaped strings]].

## Escaped strings

!"text" is a string literal that takes FreeBASIC's escapes, except \u. A \ and
the characters after it are one escape, and stand for one byte. An escaped
string works wherever a string literal does, in a string CONST too. A string
with no ! keeps each \ as it is.

```
PRINT !"\27[7mREVERSE\27[0m"
PRINT !"A\\B\"C"; " C:\DOS"
```

The second line prints A\B"C C:\DOS.

- \a is 7, \b 8, \t 9, \n 10, \l 10, \v 11, \f 12 and \r 13.
- \\ is \, \" is " and \' is '. A \" does not end the string.
- \ and 1 to 3 decimal digits is that byte: \27 is 27, \0 is 0.
- \&h and 1 or 2 hex digits, \&o and 1 to 3 octal digits, and \&b and 1 to 8
  binary digits: \&h1B, \&o33 and \&b11011 are 27.
- Letters may be upper or lower case: \T is \t, and \&H1b is \&h1B.
- The digits stop at the most for their kind: !"\0654" is A, then 4.
- The ! comes right before the quote. ! "A" stops the compile with SYNTAX
  ERROR.
- Any other character after the \ or the \&, \u among them, or no digit
  after \&h, \&o or \&b, stops the compile with BAD ESCAPE.
- A value over 255, such as \256 or \&o400, stops the compile with ESCAPE OUT
  OF RANGE.
- A \ at the end of the line stops the compile with MISSING QUOTE.

See [[Strings]], [[CONST]], [[Tags]].

## Tags

A tag in a string literal is a name in braces, and stands for an ANSI escape
sequence of the console. Tags work in every string literal, with or without
the !.

```
CONST STATUS$ = "{BLACK}{ON WHITE}"
PRINT STATUS$; " Saved{CLEAR EOL}{NORMAL}"
```

The first line makes STATUS$ Esc[30;47m, 7 bytes.

| Tag | Sequence |
|---|---|
| {CURSOR HOME} | Esc[H |
| {CLS} | Esc[2J |
| {CLEAR EOL} | Esc[K |
| {NORMAL} | Esc[0m |
| {REVERSE} | Esc[7m |
| {BLACK} {RED} {GREEN} {YELLOW} {BLUE} {MAGENTA} {CYAN} {WHITE} | Esc[30m to Esc[37m |
| {ON BLACK} {ON RED} {ON GREEN} {ON YELLOW} {ON BLUE} {ON MAGENTA} {ON CYAN} {ON WHITE} | Esc[40m to Esc[47m |

- Upper and lower case are the same: {on white} is {ON WHITE}. The words take
  one space between them.
- An m tag right after another m tag joins its sequence, up to 4 parameters:
  {NORMAL}{RED}{ON BLUE}{REVERSE}{GREEN} is Esc[0;31;44;7m Esc[32m.
- An escape does not join a tag: !"\27[0m{RED}" is Esc[0m Esc[31m.
- {{ is one {. A } alone stays as it is: "{{A}" prints {A}.
- Any other {, an unknown name, or a { with no } before the quote stops the
  compile with BAD TAG.
- The tags give the same bytes as the CONSTs of lib/CONS.SYI: {CLEAR EOL} is
  CONS.CLEAR_EOL$.

See [[Strings]], [[Escaped strings]].

## Pointers

AddrOf(name) is the address of a variable, an array or a string, as a UWORD.
@name is the same. ContentsAt and ContentsAtW read and write memory at any
address.

```
DIM X AS UBYTE, P AS UWORD, W AS UWORD
X = 42
P = AddrOf(X)
PRINT ContentsAt(P)          ' 42
ContentsAt(P) = 7            ' X is now 7
ContentsAtW(AddrOf(W)) = 1000
```

- ContentsAt(a) is the UBYTE at address a, as PEEK(a) is.
- ContentsAt(a) = v writes the UBYTE v to a, as POKE a, v does.
- ContentsAtW(a) is the UWORD at a and a + 1, low byte first.
- ContentsAtW(a) = v writes the UWORD v to a and a + 1.
- The address is any UWORD expression: ContentsAt(P + 3) = 33.
- A constant address or AddrOf(name) compiles to one load or store.
- ContentsAt(@X + B), with @X an address such as @X, AddrOf(X) or @S$ + 2,
  and B a UBYTE variable, is LDY B, then LDA or STA X,Y: 6 bytes.
- ContentsAt(P + B), with P a WORD or UWORD variable and B a UBYTE variable,
  puts P in a zero-page pointer and B in Y: 15 bytes. B may come first:
  ContentsAt(B + P).
- Any other address goes through a pointer at run time. So do (P + B) in its
  own brackets, P + B + 1, a BYTE B, and ContentsAtW.
- Trap: ContentsAt(P + B) = v and ContentsAt(@X + B) = v read P and B after
  v. A FUNCTION in v that changes P or B moves the store.
- In ASM, AddrOf(name) is two bytes, as @name is.
- PEEK and POKE work as well.
- Case does not matter: AddrOf and ADDROF are the same word.
- ADDROF, CONTENTSAT and CONTENTSATW are reserved words.
- AddrOf(X with no closing bracket stops the compile with MISSING ).
- ContentsAt 5 = 1 stops the compile with MISSING ( AFTER CONTENTSAT.

### StringAt

StringAt(a) is the string whose block is at address a. a is a WORD
expression, such as a WORD that holds @S$.

```
DIM NAMES(2) AS UWORD, FIRST$ * 12, SECOND$ * 12, I AS UBYTE
SUB SHOUT(T$)
  T$ = UCASE$(T$)
END SUB
FIRST$ = "ada"
SECOND$ = "grace"
NAMES(0) = @FIRST$
NAMES(1) = @SECOND$
FOR I = 0 TO 1
  SHOUT(StringAt(NAMES(I)))
  PRINT StringAt(NAMES(I)); LEN(StringAt(NAMES(I)))
NEXT I
```

This prints ADA 3, then GRACE 5.

- StringAt(a) works wherever a string is read: PRINT, LEN, ASC, the
  compares, +, MID$.
- Passed to a STRING parameter, the parameter is the string at a. An
  assignment to the parameter changes that string.
- Passed to an AS CONST parameter, it passes with no copy.
- StringAt(a) cannot be assigned. StringAt(P) = "X" stops the compile with
  STRINGAT CANNOT BE ASSIGNED. Pass it to a STRING parameter to change the
  string.
- Through a WORD variable, or an array element at a constant index, StringAt
  reads through that WORD. Any other a is stored in a hidden WORD, 2 bytes, of
  the statement.
- A string argument, such as StringAt("X"), stops the compile with TYPE
  MISMATCH.
- STRINGAT is a reserved word.

See [[Arrays]], [[Strings]], [[Declarations]], [[ASM]], [[Pointers to SUBs]].

## Pointers to SUBs

DECLARE SUB or DECLARE FUNCTION names a signature. A variable, an array or a
parameter AS that name is a pointer: a WORD that holds the address of a SUB or
FUNCTION with that signature. @name takes the address, and CALL p WITH
(arguments) calls through it.

```
DECLARE FUNCTION STEP_BY(N AS UWORD) AS UWORD
DIM NEXT_VALUE AS STEP_BY, V AS UWORD
FUNCTION DOUBLE(N AS UWORD) AS UWORD
  RETURN N * 2
END FUNCTION
FUNCTION PLUS_ONE(N AS UWORD) AS UWORD
  RETURN N + 1
END FUNCTION
NEXT_VALUE = @DOUBLE
V = CALL NEXT_VALUE WITH (5)
NEXT_VALUE = @PLUS_ONE
PRINT V; CALL NEXT_VALUE WITH (V)
```

This prints 10  11.

- DECLARE stands outside a SUB, in the main program or a namespace. DECLARE
  is a reserved word.
- DIM P AS name, DIM T(n) AS name and a parameter H AS name make pointers.
- @name of a SUB or FUNCTION is allowed only where a pointer is wanted: in an
  assignment to a pointer, or as the argument of a pointer parameter.
- The SUB must match the signature: the same result type, the same number of
  parameters, and each parameter of the same type, sign, AS CONST, and ENUM or
  signature. The names and the defaults may differ.
- CALL p WITH (arguments) is a statement. With a FUNCTION signature it also
  works in an expression. p is a pointer variable, array element or parameter.
- A pointer that holds 0 calls address 0. Test it first:
  IF P <> 0 THEN CALL P WITH (1).
- A call through a pointer counts as a call to each SUB whose @ was taken for
  its signature. The SUBs of one signature share the memory of their
  parameters.
- A call is the argument stores, the pointer load and a 3-byte JSR. A program
  that calls through a pointer links a 7-byte routine once.
- A SUB whose @ is in code that runs is kept in the program.

### Pointers in regions and ROM banks

- @ of a SUB in a region is the address of its 7-byte veneer in low RAM,
  wherever the @ is. A direct call from low RAM uses the same veneer. A call
  through it goes through bank_call, about 145 cycles.
- A pointer call in a region's code goes through the region's gate. A SUB in
  low RAM that selects another bank returns with the region's bank selected.
- With #ROMBANKS, a pointer holds an address in the first bank. @ of a SUB in
  a later bank is the address of its veneer in the first. A pointer call in a
  later bank runs through the bank switch at $FF75, in the first bank.

### Errors with pointers

- NO POINTER TYPE FOR @name: @ of a SUB where no pointer is wanted.
- name DOES NOT MATCH signature: the SUB differs from the signature.
- NOT A POINTER: name: CALL name WITH, and name is not a pointer.
- MISSING WITH: CALL p with no WITH, as in CALL P(1).
- SUB p HAS NO VALUE: CALL p WITH in an expression, with a SUB signature.
- A CALL IN A POINTER: the pointer expression holds a call, as in
  CALL T(F()) WITH (1).
- DECLARE IN A SUB.
- SUBS CALL EACH OTHER: a SUB calls through a pointer of its own signature,
  or through a loop of such calls.

See [[Subroutines]], [[Code in RAM banks]], [[Two or three ROM banks]].

# Commands

## Control

IF chooses, and DO, FOR and REPEAT loop. EXIT leaves a loop, CONTINUE starts its
next pass, GOTO jumps to a label, and END ends the program.

A condition is true when it is not 0. A compare is compiled straight to a branch,
with no 0 or 1 in between. AND and OR between compares stop as soon as the answer
is known: in A AND B, B is not tested when A is false.

AND and OR are bitwise, so IF A AND 4 tests bit 2. To test two values for not 0,
write IF A <> 0 AND B <> 0.

See [[IF]], [[SELECT CASE]], [[DO]], [[FOR]], [[REPEAT]], [[EXIT and CONTINUE]],
[[GOTO]], [[END]], [[Operators]].

## IF

A block, with any number of ELSEIF parts and one ELSE. THEN is optional at the
end of the line. ENDIF can be written END IF.

```
DIM N AS UWORD
IF N = 0
  PRINT "NONE"
ELSEIF N < 10 THEN
  PRINT "A FEW"
ELSE
  PRINT "MANY"
ENDIF
```

On one line, with THEN and one statement. A one-line IF has no ELSE.

```
IF K = 27 THEN PRINT "ESC"
IF K = 13 THEN EXIT DO
IF N > 100 GOTO DONE
```

A part before ELSEIF or ELSE that ends in RETURN, GOTO, EXIT, CONTINUE or END
has no jump to ENDIF.

A part whose condition is a constant that is never true is left out of the
PRG, and so are the parts after a condition that is always true. A SUB called
only from a part left out is left out too.

```
CONST DEBUG AS UBYTE = 0
IF DEBUG THEN PRINT "TRACE"    ' no code
```

- A GOTO or GOSUB into a part left out stops the compile with JUMP INTO A
  BRANCH LEFT OUT, at line 0.

## SELECT CASE

SELECT CASE v ... END SELECT runs the first CASE whose test matches v. v is a
number or a string. ENDSELECT is the same as END SELECT.

```
DIM N AS UBYTE, M$ * 8
SELECT CASE N
  CASE 1
    PRINT "ONE"
  CASE 2, 4
    PRINT "TWO OR FOUR"
  CASE 5 TO 7
    PRINT "FIVE TO SEVEN"
  CASE IS >= 8
    PRINT "EIGHT UP"
  CASE ELSE
    PRINT "NONE"
END SELECT
SELECT CASE M$
  CASE "IF", "ELSE"
    PRINT "FLOW"
END SELECT
```

- A test is a value, a range low TO high with both ends in, or IS with =, <>,
  <, >, <= or >= and a value. Commas separate the tests of a CASE.
- CASE ELSE is last, and runs when no CASE before it ran. A CASE after it stops
  the compile with CASE AFTER CASE ELSE.
- It compiles to the same code as an IF and ELSEIF chain. A CASE that ends in
  RETURN, GOTO, EXIT, CONTINUE or END has no jump to END SELECT.
- A variable is read again at each test. Any other number is worked out once.
- A string selector is a variable or a literal. Any other string stops the
  compile with SELECT CASE NEEDS A STRING VARIABLE.
- Trap: a function in a test that changes the selector variable changes the
  tests after it.

## DO

DO ... LOOP, with a WHILE or UNTIL test at the top, at the bottom, at both or at
neither. With no test the loop runs until EXIT DO.

```
DIM N AS UWORD
DO WHILE N < 10
  N = N + 1
LOOP
DO
  N = N - 1
LOOP UNTIL N = 0
```

A test at the top is compiled at the bottom, so it costs no more per pass.

## FOR

FOR v = a TO b [STEP k] ... NEXT [v]. The variable is a BYTE, UBYTE, WORD or
UWORD. STEP is a constant, 1 when it is left out. STEP -1 counts down.

```
DIM I AS UBYTE, W AS UWORD
FOR I = 0 TO 255
  POKE $0400 + I, I
NEXT
FOR W = 1000 TO 0 STEP -100
  PRINT W
NEXT W
```

- The body runs zero times when the range is empty.
- The test is made before the step, so FOR I = 0 TO 255 ends, and I never wraps.
- After the loop, v holds the last value the body saw: 255 above.
- The TO value is read once, at the start.
- A signed counter counts through 0 and takes negative limits and steps: FOR
  B = 2 TO -2 STEP -1 runs 2, 1, 0, -1, -2.
- STEP may be a negative CONST: STEP N with CONST N AS BYTE = -2 counts down
  by 2.
- A constant TO value outside the counter's type stops the compile with TO
  VALUE OUT OF RANGE, as FOR B = 0 TO 200 does with B a BYTE. Over an unsigned
  counter's range it stops with TO VALUE TOO BIG.
- A LONG or ULONG counter stops the compile with A FOR COUNTER IS A BYTE OR A
  WORD.
- A signed counter's STEP is at most half the range: 128 for a BYTE, 32768 for
  a WORD. A bigger STEP stops the compile with STEP TOO BIG.

## REPEAT

REPEAT n ... END REPEAT runs the body n times. n is read once. REPEAT 0 skips the
body. With no count the loop runs until EXIT REPEAT. ENDREPEAT is the same as
END REPEAT.

```
REPEAT 3
  PRINT "HI"
END REPEAT
```

It has no loop variable, so it is the fastest counted loop.

## EXIT and CONTINUE

EXIT DO, EXIT FOR and EXIT REPEAT leave the innermost loop of that kind. CONTINUE
goes to the test, or the step, of the innermost loop.

```
DIM I AS UBYTE
FOR I = 1 TO 10
  IF I = 3 THEN CONTINUE
  IF I = 8 THEN EXIT FOR
  PRINT I
NEXT
```

## GOTO

GOTO jumps to a label. A label is a name and a colon, alone on its line.

```
GOTO DONE
PRINT "SKIPPED"
DONE:
END
```

## END

END ends the program and returns to the program that ran it. END code returns
code as the exit code, a byte. END alone returns 0. A constant code outside 0
to 255 stops the compile with EXIT CODE OUT OF RANGE. A variable's code keeps
its low byte. END works anywhere, in a SUB too.

```
DIM MISSING AS UBYTE
MISSING = 3
IF MISSING = 0 THEN END
END MISSING
```

- A run-time error ends the program with exit code 255.
- Errors: a string code, as in END "B", stops the compile with TYPE MISMATCH.

## PRINT

PRINT items writes numbers and strings to standard output, the screen unless the
shell sends it to a file. PRINT alone ends the line.

```
DIM N AS UWORD, S$ * 10
N = 42
S$ = "ABC"
PRINT "TOTAL"; N
PRINT S$; S$, S$
PRINT 1; -2; 3
PRINT "NO LINE END";
```

This prints:

```
TOTAL 42
ABCABC        ABC
 1 -2  3
NO LINE END
```

- An item is any expression: PRINT N * 2; LEFT$(S$, 2).
- ; prints the next item right after the last. Two items with nothing between
  them do the same: PRINT "TOTAL" N.
- , moves to the next print zone. The zones start at columns 0, 14, 28, 42 and
  56. From column 56 on, a comma starts a new line.
- A ; or , at the end leaves the cursor on the line. Without it PRINT ends the
  line.
- A number has a space after it, and a space or a minus sign in front.
  LTRIM$(STR$(N)) has neither: PRINT LTRIM$(STR$(N)); "%" prints 42%.
- A compare prints 1 or 0.
- CHR$(34) prints a quote.
- There is no TAB, SPC or USING. [[POS]] moves the cursor, and STR.PADL of
  STR.SYI lines up numbers: PRINT STR.PADL(STR$(N), 6).
- Colors and other screen codes go in the string. See [[Tags]] and
  [[Escaped strings]].
- PRINT #F writes to a file. See [[Files]].

See [[Strings]], [[POS]], [[Files]].

## GETKEY

GETKEY() gives the next key from the keyboard buffer as a UBYTE, or 0 when no
key is waiting. It does not wait. The brackets are required.

```
DIM K AS UBYTE
DO
  K = GETKEY()
LOOP UNTIL K <> 0
PRINT K
```

The value is the key's character code: 13 is ENTER. An extended key, such as
an arrow or F1, gives 0, then its scan code at the next GETKEY(). KEYS.SYI names
the codes.

- Trap: 0 is both no key and the start of an extended key.
- GETEXTKEY() gives an extended key in one call.

See [[GETEXTKEY, WAITKEY and KEYMODS]], [[The STOP key]].

## GETEXTKEY, WAITKEY and KEYMODS

GETEXTKEY() gives the next key as a UWORD, or 0 when no key is waiting. It
does not wait. WAITKEY() waits for a key, the cursor blinking, and gives it as
GETEXTKEY() does. The brackets are required.

- A plain key gives its character code, 1 to 255: 13 is ENTER.
- An extended key, such as an arrow or F1, gives its scan code * 256: Up
  gives $4800.
- A key over 255 is an extended key.

KEYMODS() gives the modifier bits of the last GETEXTKEY() or WAITKEY() as a
UBYTE: 1 Shift, 4 Caps Lock on, 64 Alt, 128 Ctrl. KEYS.SYI names the keys
KEY_UP, KEY_F1 and so on, and the bits MOD_SHIFT to MOD_CTRL.

```
#INCLUDE "KEYS.SYI"
DIM K AS UWORD
K = WAITKEY()
IF K = KEYS.KEY_UP THEN PRINT "UP"
IF K > 255 THEN PRINT "SCAN CODE"; K >> 8
IF (KEYMODS() AND KEYS.MOD_CTRL) <> 0 THEN PRINT "CTRL"
```

- KEYMODS() gives 0 before the first GETEXTKEY() or WAITKEY().
- Ctrl+2 gives KEY_CTRL_2, $0300.

See [[GETKEY]], [[The STOP key]].

## The STOP key

Ctrl+C is the STOP key. A program starts with Ctrl+C ending it: the DOS prints
^C and the program ends with exit code 0. DOS.STOP_KEY(mode), in DOS.SYI, sets
what Ctrl+C does. The modes are the members of DOS.STOP:

- OFF: Ctrl+C is a key like any other, code 3.
- ENDS: Ctrl+C ends the program. Each program starts in ENDS.
- CATCH: Ctrl+C is dropped and sets a flag. DOS.STOP_PRESSED() gives 1 when the
  flag is set, and clears it.

```
#INCLUDE "DOS.SYI"
DIM K AS UBYTE
DOS.STOP_KEY(CATCH)
DO
  K = GETKEY()
  IF K <> 0 THEN PRINT K
LOOP UNTIL DOS.STOP_PRESSED() = 1
PRINT "STOPPED"
```

- Ctrl+C is seen only while the program asks for a key: GETKEY, GETEXTKEY,
  WAITKEY, INPUT and LINPUT. A long loop that asks for no key cannot be
  stopped.
- The mode belongs to the program. A program it runs starts in ENDS, and the
  mode comes back when that program ends.
- STOP_KEY sets DOS.ERROR to 13 for a mode above 2.

See [[ENUM]], [[GETKEY]].

## POS

POS(n) gives a UBYTE:

- POS(0): the cursor column, from 0.
- POS(1): the cursor row, from 0.
- POS(2): the screen's rows, 30.
- POS(3): the screen's columns, 80.

POS(2) and POS(3) ask the DOS each time; no copy is stored.

POS(0) = v moves the cursor to column v and keeps the row. POS(1) = v moves it
to row v and keeps the column. v is any expression and is used as a UBYTE.

POS(1) = v with v of 128 or more does not move the cursor. POS(1) = $C0 hides
the cursor and POS(1) = $80 shows it. Write them as CURSOR OFF and CURSOR ON.
See [[CURSOR ON and OFF]].

The number in the brackets must be a number, not a variable or an expression.
A read of anything but 0 to 3 is the compile error "POS NEEDS 0 TO 3". An assignment to anything but
POS(0) or POS(1) is the compile error "POS NEEDS 0 OR 1".

```
DIM C AS UBYTE
PRINT "ABC";
C = POS(0)
PRINT C
POS(0) = C * 3 + 1
PRINT POS(0)
```

This prints 3 after ABC, then 10 starting at column 10.

## CURSOR ON and OFF

CURSOR OFF hides the cursor while the program waits for a key. CURSOR ON shows
it again. Neither moves the cursor.

```
DIM K AS UWORD
CURSOR OFF
PRINT "PRESS A KEY"
K = WAITKEY()
CURSOR ON
```

- CURSOR OFF is the same code as POS(1) = $C0, and CURSOR ON as POS(1) = $80.
- The cursor shows again when a program ends: this one, or one it runs.
- CURSOR is not a reserved word. It is the statement only when ON or OFF
  follows it, so a variable may be named CURSOR.

See [[POS]], [[GETEXTKEY, WAITKEY and KEYMODS]].

## INPUT and LINPUT

INPUT reads what the user types into number and STRING variables. It prints
"? " first. A string and a semicolon after INPUT are printed before the "? ".

```
DIM AGE AS UWORD, N$ * 20
INPUT "NAME"; N$
INPUT "AGE"; AGE
PRINT N$; AGE
```

- Each variable takes one field. A field ends at a comma or at RETURN.
- Several variables take their fields from one line: INPUT A, B$ takes 5,BOB.
- The rest of the line after the last field is dropped.
- When RETURN comes before the last field, the next field is read from a new
  line, with no prompt.
- A number field is read as VAL reads it. A signed variable takes a minus
  sign. A LONG or ULONG variable is read in 32 bits.
- A string field is cut at the string's size.
- The variable can be an array element or a field of one: INPUT A(I), R(2).NAME.
  The index is worked out before its field is read.

LINPUT reads a whole line into a STRING variable, commas and quotes included. It
prints no prompt. A line longer than the string is cut.

```
DIM L$ * 80
LINPUT L$
```

## Subroutines

A SUB runs its body and has no value. A FUNCTION has a value and is used in an
expression.

SUB name(parameters) ... ENDSUB. ENDSUB can be written END SUB. A SUB is called
by its name and its brackets. CALL in front is optional. The brackets are not:
they make the name a call, even with no arguments.

```
SUB SHOW(N AS UBYTE)
  PRINT N
ENDSUB
SHOW(7)
CALL SHOW(7)
```

- A parameter is a BYTE, UBYTE, WORD, UWORD or STRING. A number parameter
  needs AS: SUB SHOW(N) stops the compile with MISSING AS: N. A STRING
  parameter takes the $ mark or AS STRING.
- An argument is worked into its parameter's type: a UWORD into a UBYTE
  parameter keeps its low byte. A STRING parameter has no size, and the SUB
  works on the caller's string. See [[Strings]].
- The number of arguments must match the parameters.
- RETURN leaves the SUB at once. In a SUB, RETURN has nothing after it.
- A SUB name with a $, or an AS type after the brackets, stops the compile
  with SUB WITH A TYPE: USE FUNCTION.
- A SUB or a FUNCTION may be called before it is written.
- The main program jumps over a SUB or a FUNCTION, so either can sit anywhere
  outside a block.
- A SUB or a FUNCTION cannot call itself. One that calls itself stops the
  compile with A SUB CANNOT CALL ITSELF.
- SUBs and FUNCTIONs cannot call each other. A loop of calls between them, A
  calls B and B calls A or a longer loop, stops the compile with SUBS CALL EACH
  OTHER at the line of one of the calls.

### FUNCTION

FUNCTION name(parameters) AS type ... ENDFUNCTION. ENDFUNCTION can be written
END FUNCTION. The parameters and the call are as in a SUB. AS after the
brackets gives the type of the value. RETURN gives the value.

```
FUNCTION MAX(A AS UWORD, B AS UWORD) AS UWORD
  IF A > B THEN RETURN A
  RETURN B
ENDFUNCTION
FUNCT HALF(N AS UWORD) AS UWORD
  RETURN N / 2
END FUNCT
DIM T AS UWORD
T = MAX(3, HALF(100))
```

- A number FUNCTION with no AS stops the compile with MISSING AS: name. A
  STRING FUNCTION may take the $ mark in place of AS, as in STRING results
  below.
- FUNCT is FUNCTION and ENDFUNCT is ENDFUNCTION, so END FUNCT is END FUNCTION.
  Every source has them, as if it began with BIND FUNCT FUNCTION and BIND
  ENDFUNCT ENDFUNCTION.
- A FUNCTION needs at least one RETURN with a value. Its end, when the body
  reaches it, gives 0, or "" in a STRING FUNCTION.
- A FUNCTION may be called as a statement. The value is lost.
- The end must match the start. END SUB or ENDSUB in a FUNCTION stops the
  compile with ENDSUB IN A FUNCTION. END FUNCTION or ENDFUNCTION in a SUB
  stops it with ENDFUNCTION IN A SUB.
- END FUNCTION outside a SUB or a FUNCTION stops the compile with ENDFUNCTION
  WITHOUT FUNCTION.
- A FUNCTION still open at the end of the source stops the compile with
  FUNCTION WITHOUT ENDFUNCTION at the FUNCTION line. A SUB gives SUB WITHOUT
  ENDSUB.

### STRING results

A FUNCTION that returns a STRING has the $ mark or AS STRING: FUNCTION
FIRST3$(S$) or FUNCTION WRAP(T AS STRING) AS STRING. Its value is assigned,
printed, compared and joined with + as any string is.

```
DIM A$ * 20
FUNCTION FIRST3$(S$)
  RETURN MID$(S$, 1, 3)
ENDFUNCTION
A$ = FIRST3$("HELLO")
PRINT FIRST3$("WORLD") + "!"
```

- A STRING result is at most 255 characters. An assignment cuts it to the
  size of the destination.
- A STRING result passed to a SUB or a FUNCTION is passed as a copy.

### Default values

= value after a parameter gives it a default. A call may leave out the
trailing arguments that have defaults.

```
FUNCT TWICE(N AS UWORD, BY AS UWORD = 2) AS UWORD
  RETURN N * BY
END FUNCT
PRINT TWICE(21); TWICE(21, 3)
```

This prints 42  63.

- A number default is a constant expression with no brackets. It may name a
  CONST. A variable stops the compile with BAD DEFAULT: name.
- A STRING default is one string literal.
- Each parameter after one with a default needs one, or the compile stops
  with NO DEFAULT: name.
- A call that leaves out an argument with no default stops the compile with
  WRONG NUMBER OF ARGUMENTS.

### AS CONST parameters

T$ AS CONST makes a STRING parameter read-only. A literal argument is passed
by its own address, with no copy.

```
SUB LABEL(ROW AS UBYTE, TEXT$ AS CONST, MARK$ AS CONST = "")
  POS(1) = ROW
  POS(0) = 0
  PRINT TEXT$; MARK$
END SUB
LABEL(2, "NAME")
LABEL(3, "PHONE", " *")
```

- AS CONST follows a name with the $ mark. N AS CONST and T AS STRING AS
  CONST stop the compile with SYNTAX ERROR.
- A string variable is passed by its address, as to a plain STRING parameter.
- The address of a literal stays valid after the call, so a SUB may keep
  AddrOf(TEXT$) and read the text later.
- An assignment to the parameter, or INPUT or LINPUT into it, stops the
  compile with CONST PARAMETER: name.
- Passed on to a plain STRING parameter, it is copied first. Passed on to an
  AS CONST parameter, it is passed as it is.
- A default is one string literal: MASK$ AS CONST = "". A call that leaves the
  argument out passes the literal with no copy.

### Locals

Parameters, and names DIMed in a SUB or a FUNCTION, are its locals. In this
section SUB means either. A local with the same name as a main program variable
hides it inside the SUB. Main program variables DIMed before the SUB can be
used in it. Labels belong to the SUB too, so no GOTO crosses into or out of
one.

- A local does not keep its value between calls.
- A UBYTE or UWORD local, and a local array, starts undefined. Set it before you
  read it.
- A local string is set empty each time its DIM line runs.
- Only the SUB itself can name its locals. Inside SHOW, SHOW.N is N. Outside
  SHOW, PRINT SHOW.N stops the compile with LOCAL TO A SUB: SHOW.N.
- The locals of one SUB take at most 16384 bytes. The DIM that passes it stops
  the compile with LOCALS TOO BIG.
- The SUBs of one level of the call graph share the memory of their locals.
  The compiler does not see a call through SYS. A SUB called that way may
  share that memory with a SUB that is running. A call through a pointer
  counts as a call to each SUB whose @ was taken for its signature. See
  [[Pointers to SUBs]].
- The main program's variables are not locals. Each has its own address and
  keeps its value.

## Namespaces

NAMESPACE name ... END NAMESPACE groups names. Inside it a name is used bare.
Outside it the name is qualified with a dot. ENDNAMESPACE is the same as END
NAMESPACE.

```
NAMESPACE GFX
  DIM COLOR AS UBYTE
  SUB PLOT(X AS UWORD, Y AS UBYTE)
    POKE $9F20, COLOR
  ENDSUB
END NAMESPACE
GFX.COLOR = 5
GFX.PLOT(10, 20)
```

- A namespace body holds DIM, VAR, CONST, ENUM, SUB, FUNCTION, BIND, ERRORS
  and other namespaces, and nothing that runs.
- A namespace may hold namespaces: OUTER.INNER.B is B in INNER in OUTER.
- A NAMESPACE with the name of one already made opens it again, to add names.
- A name is found in the SUB or FUNCTION first, then in each namespace around
  it, then in the main program. Inside OUTER, INNER.B and OUTER.INNER.B are the
  same.
- A SUB's parameters and DIMs are local to it. Outside the SUB, SHOW.N stops
  the compile with LOCAL TO A SUB: SHOW.N.
- UXC is a reserved name.

See [[BIND]], [[Types]], [[Subroutines]].

## BIND

BIND name = target gives a second name to a variable, an array, a constant, a
SUB, a FUNCTION or a namespace. It costs nothing at run time.

```
BIND G = GFX
BIND P = GFX.PLOT
BIND C = GFX.COLOR
P(1, 2)
```

- The new name has the same mark as the target: BIND C$ = GFX.COLOR stops the
  compile with BIND NEEDS THE SAME MARK.
- A BIND belongs to the scope it is written in. A BIND in a SUB is the SUB's.
- A label cannot be bound.

See [[Namespaces]].

## Files

OPEN opens a file or a device by its 6502DOS path and returns a handle. PRINT #
writes to the handle, INPUT # and LINPUT # read from it, and CLOSE closes it.
READ and WRITE move bytes between the handle and memory.

```
DIM F AS UWORD
F = OPEN("C:\LOG.TXT", O.WRITE)
IF F = NOFILE
  PRINT "CANNOT OPEN"
  END
ENDIF
PRINT #F, "SCORE"; 120
CLOSE F
```

When the program ends, 6502DOS closes every handle it left open.

### OPEN

F = OPEN(name$, mode) returns a handle, a UWORD. The name is a literal or any
string expression. It is a 6502DOS path, such as C:\DATA\LOG.TXT, or a device
name, such as CON. A path with no drive is on the current drive. The mode is one
of three names, written as the argument itself:

- O.READ opens the file to read.
- O.WRITE makes the file, and empties one that is there. The handle reads and
  writes.
- O.APPEND opens the file to write at its end, and makes the file when it is
  missing.

Any other mode stops the compile with MODE MUST BE O.READ, O.WRITE OR O.APPEND.

OPEN returns NOFILE when 6502DOS cannot open or make the file: the file is
missing for O.READ, a directory of the path is missing, the file is read-only
for O.WRITE or O.APPEND, or no open-file entry is free. NOFILE is a built-in
constant, 65535.

- 6502DOS has 8 open-file entries in all, and the console takes one. Files
  that a parent program holds open take entries too.
- PRINT # and WRITE to a handle opened with O.READ write nothing.
- O.APPEND on a file that is there gives a handle that only writes. READ from
  it returns 0, and INPUT # and LINPUT # read nothing.

### PRINT # and CLOSE

PRINT #F, items works as PRINT does, and writes to the handle.

- Each line ends with CR LF, 13 and 10. A trailing ; leaves them out.
- A comma between items writes a "," character, not spaces to a print zone.
- A number has a space before and after it, as on the screen.
  PRINT #F, "AB"; 5, "CD" writes AB 5 ,CD and CR LF.
- A constant handle 0, 1 or 2 is standard output: PRINT #2, "HI" is
  PRINT "HI". A handle in a variable writes to that handle.
- A handle that is not open stops the program with ?FILE NOT OPEN ERROR AT
  $xxxx.

CLOSE F closes the handle. CLOSE of handle 0, 1 or 2 does nothing. CLOSE of a
handle that is not open, NOFILE included, does nothing.

### INPUT #, LINPUT # and EOF

INPUT #F, variables reads fields from the file. LINPUT #F, L$ reads a whole
line, commas and quotes included. EOF(F) is 1 when the next read would return
nothing, and 0 otherwise.

```
DIM F AS UWORD, L$ * 80
F = OPEN("DATA.TXT", O.READ)
IF F = NOFILE
  PRINT "NO FILE"
  END
ENDIF
DO WHILE NOT EOF(F)
  LINPUT #F, L$
  PRINT L$
LOOP
CLOSE F
```

- A field ends at a comma or at the end of a line. A number variable gets the
  field's value as VAL reads it. A LONG or ULONG variable is read in 32 bits.
- The rest of the line stays for the next read. Keyboard INPUT drops it.
- No prompt string is allowed after #F,.
- A line ends at CR, LF or CR LF. The line ending is not stored.
- A field or line longer than the string is cut, and the rest of it is skipped.
- At the end of the file a string gets "" and a number gets 0.
- EOF is 1 right after an empty file is opened. EOF(NOFILE) is 1.
- Handle 0 is standard input: LINPUT #0, L$ reads it.
- A read from a handle that is not open stops the program with ?FILE NOT OPEN
  ERROR AT $xxxx.

See [[INPUT and LINPUT]].

### READ and WRITE

N = READ(F, address, max) reads up to max bytes from the file into memory at
the address. It returns the count read, a UWORD. WRITE F, address, count
writes count bytes from memory at the address to the file.

```
DIM F AS UWORD, N AS UWORD, B(100) AS UBYTE
F = OPEN("DATA.BIN", O.READ)
N = READ(F, @B, 100)
CLOSE F
F = OPEN("COPY.BIN", O.WRITE)
WRITE F, @B, N
CLOSE F
```

- The address is any UWORD expression. @B is the address of an array or a
  variable. @S$ + 2 is the text of a string, after its max and length bytes.
  A number such as $A000 is a fixed address.
- Bytes move as they are, CR, LF and 0 included. No line ending is added or
  dropped.
- READ returns 0 at the end of the file, and on any error but a handle that
  is not open.
- READ, INPUT #, LINPUT # and EOF can be mixed on the same handle. EOF stays
  right after a READ.
- READ(0, ...) reads standard input. WRITE 1 writes to standard output, and
  WRITE 2 to standard error. WRITE 1, @S$ + 2, 2 prints the first two
  characters of S$.
- READ or WRITE on a handle that is not open, NOFILE included, stops the
  program with ?FILE NOT OPEN ERROR AT $xxxx.
- PRINT #, INPUT # and LINPUT # make a 6502DOS call for each character. READ
  and WRITE make one call for the whole block.

See [[Arrays]] and [[Strings]] for @name.

## ASM

ASM puts bytes into the code where the statement stands. ASM with items puts
them in on one line. ASM alone opens a block, and END ASM or ENDASM closes it.
When the bytes end, the program goes on with the next statement.

```
DIM N AS UBYTE, W AS UWORD
ASM $A9, 65, $20, $FFD2      ' lda #65 : jsr CHROUT
ASM
    $A9, 66          ' lda #66
    $8D, @N          ' sta N
    $8D, @W + 1      ' sta the high byte of W
END ASM
```

- A line of a block is a 65C02 instruction or a list of items split by commas.
- A line may start with a label, name:.
- Empty lines and comments are allowed in a block.
- The code must keep X. X indexes the expression stack.

### Items

An item is a constant expression, @name or AddrOf(name). The compiler folds
it to a value.

- A constant 0 to 255 is one byte.
- A constant 256 to 65535 is two bytes, low byte first.
- A negative constant n is 65536 + n, so -1 is two bytes, $FF, $FF.
- A LONG constant, over 65535 or under -32768, stops the compile with NUMBER
  TOO BIG.
- @name and AddrOf(name) are two bytes, the address of the variable or array.
- @name + n and @name - n, with n a constant, are addresses too.

$0050 is one byte, $50. The size follows the value, not the digits written.
Write $50, $00 for a two-byte operand below 256.

### Instructions

A line whose first word is a 65C02 mnemonic is an instruction. Upper and lower
case are the same.

```
DIM M$ * 8
DIM PTR AS UWORD AT $24
M$ = "HI"
ASM
    lda #<@M$
    sta @PTR
    lda #>@M$
    sta @PTR + 1
    ldy #2
next: lda (@PTR),y
    jsr $FFD2
    iny
    cpy #4
    bne next
END ASM
```

The operands:

- None, or A: implied, or the accumulator.
- #n, #<n, #>n: immediate. n, its low byte, its high byte.
- n, n,X, n,Y: zero page or absolute.
- (n), (n,X), (n),Y: indirect.
- label: a branch, JMP or JSR.
- name: JMP or JSR to a SUB without parameters, when the block has no label of
  that name.
- n, label: BBR0-BBR7 and BBS0-BBS7.

- An operand is a constant expression, @name or AddrOf(name).
- A known value below 256 takes the zero-page form when the instruction has
  one. A constant and the @name of a DIM ... AT are known values.
- Any other @name takes the absolute form. #<@name and #>@name are its bytes.
- An operand that starts with ( is indirect.
- A label belongs to its block. A branch, JMP or JSR may name a label further
  down.
- A block holds 32 labels, and 32 uses of a label further down.

### Errors

- An item that is not a constant or @name stops the compile with ASM TAKES A
  CONSTANT OR @NAME.
- A string item stops the compile with TYPE MISMATCH.
- An instruction without the mode its operand asks for stops the compile with
  NO SUCH ADDRESS MODE.
- An immediate or zero-page operand over 255 stops the compile with NOT A
  BYTE. So does #@name.
- A branch to a number or to @name stops the compile with BRANCH TAKES A
  LABEL.
- A branch further than 127 bytes stops the compile with BRANCH OUT OF RANGE.
- A label defined twice in a block stops the compile with DUPLICATE LABEL. So
  does a label that names a SUB.
- JMP or JSR to a SUB with parameters, or to a FUNCTION, stops the compile with
  ASM CALLS A SUB WITHOUT PARAMETERS.
- JSR to the SUB the block is in stops the compile with A SUB CANNOT CALL
  ITSELF.
- A label that the block does not define stops the compile with LABEL NOT
  FOUND, at the line that uses it.
- A 33rd label, or a 33rd use of a label further down, stops the compile with
  TOO MANY ASM LABELS.
- ASM alone with no END ASM before the end of the source stops the compile
  with ASM WITHOUT END ASM, at the line of the ASM.
- END ASM or ENDASM with no block open stops the compile with END ASM WITHOUT
  ASM.

See [[Arrays]] and [[Strings]] for @name, and [[Pointers]].

## SYS

SYS a calls the machine code at address a. The address is any UWORD
expression: a constant, a variable or @name.

```
DIM REG_A AS UBYTE AT $030C, REG_X AS UBYTE AT $030D
DIM REG_Y AS UBYTE AT $030E, REG_P AS UBYTE AT $030F
REG_A = 65
SYS $FFD2                    ' CHROUT prints A
```

- Before the call SYS loads A, X, Y and P from $030C, $030D, $030E and $030F.
  After the call it stores the four back there. X16 ROM BASIC does the same.
- DIM ... AT names the four bytes, as in the example.
- SYS ANDs P with $F3, so D and I are clear during the call.
- Carry is bit 0 of REG_P. IF REG_P AND 1 THEN PRINT "FAILED" tests the carry
  a call returns.
- The four bytes are not cleared when the program starts. Set what the call
  reads.
- The called code may change X. SYS keeps the program's X, which indexes the
  expression stack.
- A SYS to a constant address is 7 bytes of code. The routine behind it, 43
  bytes, is in the program once.
- A string address stops the compile with TYPE MISMATCH.

See [[ASM]], [[Declarations]].

# Libraries

## The GUI library

GUI.SYI, in lib/, draws text-mode forms, menus and dialogs. Its names are in
the namespace GUI.

- GUI.SYI needs KEYS.SYI, then VERA.SYI, before it. See [[Including files]].
- A SUB or FUNCTION of the library adds bytes only when a program calls it.
- Rows and columns count from 0.
- A form, a section, a control and a menu keep the address of each title,
  caption, target, mask and choices string passed to them, not a copy.
- A parameter shown with = value has a default. AS CONST marks a read-only
  STRING parameter. See Default values and AS CONST parameters in
  [[Subroutines]].

### Forms

A form is a window of controls. A program makes the form, adds its controls,
then calls SHOW, which runs the form until an event and returns it. FREE
gives the form's slots back.

```
FUNCTION CREATEFORM(TITLE$ AS CONST, ROW AS UBYTE, COLUMN AS UBYTE,
  WIDTH AS UBYTE, HEIGHT AS UBYTE, FLAGS AS UBYTE = 0) AS UBYTE
SUB STARTSECTION(HANDLE AS UBYTE, TITLE$ AS CONST, FLAGS AS UBYTE = 0)
SUB ENDSECTION()
FUNCTION SHOW(HANDLE AS UBYTE) AS UBYTE
SUB FREE(HANDLE AS UBYTE)
```

- CREATEFORM makes a form WIDTH columns by HEIGHT rows, its top left corner
  at ROW and COLUMN on the screen, and returns its handle. CENTER (255) as
  ROW or COLUMN centers it. WIDTH is at least 6 and HEIGHT at least 2.
- The controls made after CREATEFORM go in that form. CREATEFORM ends a
  section still open.
- STARTSECTION opens a section of the form HANDLE on the form's next
  automatic line, 1 column in from each side. Its top row holds TITLE$. The
  controls placed with AUTO go in it until ENDSECTION or the next
  STARTSECTION.
- ENDSECTION ends the open section. The form's next automatic line moves
  below it. With no section open it does nothing.
- FREE frees the form HANDLE, its sections and its controls. FREE(0) does
  nothing.

FLAGS of CREATEFORM and STARTSECTION, added together:

- FRAMED (1) draws a form in a box of double lines, a section in a box of
  single lines.
- TWO_COL (2) puts a section's AUTO controls in two columns, left then
  right. ONE_COL (0) is one column.
- NO_SHADOW (4) leaves out a form's shadow. A section has no shadow.

- Forms and sections take one panel each, at most 12 together. CREATEFORM
  returns 0 when all 12 are in use. STARTSECTION then opens no section, and
  the controls go on the form's lines.
- A program has at most 48 controls. A control routine returns 0 when all 48
  are in use.

### SHOW

SHOW draws a form new to it whole, gives the focus to its first control and
reads keys. It returns one of these:

- EV_DONE (253): Enter on the last control, or a form whose only controls
  are SAYs.
- EV_CANCEL (255): Esc. SHOW(0) also returns EV_CANCEL.
- EV_LEAVE (254): the user left a VALIDATE field, or pressed a key such as
  F2 that the field passes on. GUI.LEFT_FIELD holds the field's control
  number and GUI.LEFT_KEY the key.
- A button's ID, or a menu item's ID.

- A form is new to SHOW after EV_DONE, EV_CANCEL or FREE, and when another
  form was shown last.
- The next SHOW after a button gives that button the focus.
- After EV_LEAVE for a field the user left, the next SHOW moves the focus
  on. After EV_LEAVE for another key, it keeps the focus on the field.
- A form shown again after a MSGBOX keeps its focus and is not drawn again.

### Controls

Each control routine makes a control of the current form and returns its
control number. The focus moves through the controls in the order they were
made.

```
FUNCTION SAYGET(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  TARGET$, WIDTH AS UBYTE, MASK$ AS CONST = "", FLAGS AS UBYTE = 0)
FUNCTION GET(ROW AS UBYTE, COLUMN AS UBYTE, TARGET$, WIDTH AS UBYTE,
  MASK$ AS CONST = "", FLAGS AS UBYTE = 0)
FUNCTION SAY(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST)
FUNCTION CHECK(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  VALUE_AT AS UWORD, FLAGS AS UBYTE = 0)
FUNCTION RADIO(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  CHOICES$ AS CONST, VALUE_AT AS UWORD, FLAGS AS UBYTE = 0)
FUNCTION BUTTON(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  ID AS UBYTE)
FUNCTION CBO(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  CHOICES$ AS CONST, VALUE_AT AS UWORD, WIDTH AS UBYTE,
  FLAGS AS UBYTE = 0)
FUNCTION MEMO(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  WIDTH AS UBYTE, HEIGHT AS UBYTE, FLAGS AS UBYTE = 0)
FUNCTION LIST(ROW AS UBYTE, COLUMN AS UBYTE, CAPTION$ AS CONST,
  ITEMS_AT AS UWORD, ITEMS_BANK AS UBYTE, ITEM_LENGTH AS UBYTE,
  COUNT AS UBYTE, VALUE_AT AS UWORD, ROWS AS UBYTE, WIDTH AS UBYTE,
  FLAGS AS UBYTE = 0)
```

Each returns UBYTE. Placement:

- ROW and COLUMN count from the form's top left corner.
- AUTO (254) as ROW takes the form's next automatic line and moves it down.
  For a MEMO or a LIST, the next automatic line is below the control.
- AUTO as COLUMN takes the column 3 in from the form's edge, or in a TWO_COL
  section that column and the form's middle in turn. The control is then the
  open section's. A control placed at another column has no section.
- In a section with AUTO as COLUMN, a field starts a space after the
  section's longest caption, so the fields line up.

The controls:

- SAYGET: a field that edits TARGET$ with INPUT2, WIDTH characters wide,
  with CAPTION$ before it. MASK$ and FLAGS are INPUT2's, and FLAGS may add
  VALIDATE (32). A WIDTH of 0 makes a SAY.
- GET: SAYGET with no caption.
- SAY: CAPTION$ with no field. It takes no focus.
- CHECK: [X] or [ ] with CAPTION$ after it. The UBYTE at VALUE_AT is 1 when
  checked, 0 when clear. Space, Left and Right check and clear it.
- RADIO: CHOICES$ holds the choices with | between them. "Red|Green|Blue"
  draws (*) Red ( ) Green ( ) Blue. The UBYTE at VALUE_AT is the choice, 0
  for the first. Space and Right choose the next, Left the one before, both
  wrapping.
- BUTTON: < CAPTION$ >. Enter on it, or its hot key from any control of the
  form, makes SHOW return ID. ID is below EV_DONE.
- CBO: a combo box, a field WIDTH columns wide with a down arrow in its last
  column. CHOICES$ and VALUE_AT are as RADIO's. Space or Enter opens the
  list. Up and Down move through it, wrapping, Enter chooses, and Esc leaves
  the choice as it was.
- MEMO: a field of lines WIDTH by HEIGHT. See the Memo section.
- LIST: a list of ROWS rows of WIDTH columns. See the Lists section.

Pass the UBYTE of VALUE_AT as @NAME. See [[Pointers]].

WARNING: a CBO's list takes the rows from ROW + 1 to ROW + 2 + the number
of choices, and does not scroll.

### Fields and INPUT2

INPUT2 edits a field on its own, outside a form. SAYGET and GET use it.

```
FUNCTION INPUT2(ROW AS UBYTE, COLUMN AS UBYTE, TARGET$, WIDTH AS UBYTE,
  MASK$ AS CONST = "", FLAGS AS UBYTE = 0) AS UWORD
```

- The field is at ROW and COLUMN on the screen, WIDTH characters wide.
  TARGET$ takes at most its own size in characters. Longer text scrolls
  inside the field.
- Left, Right, Home, End, Backspace, Delete and Insert edit. Insert switches
  insert and type-over, and the mode holds from one call to the next.
- Enter, Tab, Esc and every other extended key end the edit. INPUT2 returns
  the key as WAITKEY() gives it. KEYMODS() tells Shift+Tab from Tab. See
  [[GETEXTKEY, WAITKEY and KEYMODS]].
- Esc puts back the text the field started with.
- At the end the field is drawn again from its first character, and the
  cursor is left after the field.

FLAGS, added together:

- PASSWORD (1) shows each character as *.
- READ_ONLY (2) lets the cursor move but not the text change.
- UPPER (4) and LOWER (8) set the case of a typed letter.
- PROPER (16) makes a typed letter upper case at the start of the text or
  after a space, lower case elsewhere.
- DRAW_ONLY (64) draws the field and returns DRAW_ONLY with no key read.

MASK$ fixes the field's length, at most TARGET$'s size. # takes a digit, A
a letter and X any character. The mask's other characters are fixed, and
the cursor skips them. TARGET$ is cut or padded to the mask's length. A
masked field types over, and Delete and Backspace put a space.
"(###)-###-####" is a phone number.

WARNING: a field that ends in the screen's last column moves the cursor to
the next line.

### Memo

A program has one memo text, at most MEMO_SIZE (2047) bytes. Every MEMO
control edits it.

```
SUB MEMO_CLEAR()
FUNCTION MEMO_LOAD(FILE_NAME$ AS CONST) AS UBYTE
FUNCTION MEMO_SAVE(FILE_NAME$ AS CONST) AS UBYTE
```

- In the memo, Enter starts a new line and Up and Down move through the
  text. Tab, Shift+Tab and Esc leave it. Esc does not put the text back.
- MEMO_CLEAR empties the text and puts the cursor at the start.
- MEMO_LOAD reads a file into the text, each CR dropped, and puts the cursor
  at the start. It returns 0, MEMO_MISSING (1) when the file does not open
  and the text is then empty, or MEMO_CUT (2) when the file is longer than
  MEMO_SIZE and the text holds its first MEMO_SIZE bytes.
- MEMO_SAVE writes the text to a file, made or emptied first, each line
  ending in LF. It returns 0, or MEMO_MISSING when the file does not open.
- A memo on the screen shows a change by MEMO_LOAD or MEMO_CLEAR when it
  next takes the focus.

### Lists

The items of LIST and LISTBOX are COUNT records of ITEM_LENGTH bytes from
ITEMS_AT, each a string padded with zeros. ITEMS_BANK is the RAM bank, with
the items at $A000 to $BFFF, or 0 for low RAM.

- The UBYTE at VALUE_AT is the item chosen, 1 for the first, or 0 for none.
  The item chosen is in the MENU_SELECTED color.
- Up, Down, PgUp, PgDn, Home and End move the choice. A letter moves it to
  the next item that starts with that letter.
- The list scrolls by the fewest rows that show the item chosen. A ^ in the
  last column of the top row and a v on the bottom row mark items above and
  below.
- With LIST_MULTI (128) in FLAGS, Space marks and unmarks the item chosen,
  and a * before an item shows its mark.
- A program has at most MOST_LISTS (4) lists. LIST returns 0 when all are in
  use.

MARKED(INDEX AS UBYTE) AS UBYTE returns 1 when item INDEX is marked, else
0. INDEX is 1 for the first item.

WARNING: one list at a time has marks. LIST with LIST_MULTI clears them.

### Menus

A form can have a menu bar on the screen's top row. SHOW draws the bar after
the form.

```
SUB MENUBAR(HANDLE AS UBYTE)
SUB BEGINMENU(TITLE$ AS CONST)
SUB MENUITEM(CAPTION$ AS CONST, ID AS UBYTE)
SUB ENDMENU()
```

- MENUBAR gives the form HANDLE an empty bar and takes it from the form that
  had it. MENUBAR(0) takes the bar away.
- BEGINMENU adds a menu titled TITLE$ after the menus before it. The items
  made after it go in it, up to ENDMENU.
- MENUITEM adds an item. Choosing it makes SHOW return ID, 1 to 252. The
  focus stays where it was.
- A CAPTION$ of "-" adds a separator, a line across the menu that the cursor
  passes over. Its ID is not used.
- Trap: a menu's first item is not a separator.
- A bar holds at most MOST_MENUS (8) menus and MOST_ITEMS (40) items. Past 8
  menus BEGINMENU does nothing and the items go in the last menu. Past 40
  items MENUITEM does nothing.
- A menu needs one item at least.

WARNING: FREE leaves the bar to the handle, and the next form made may take
that handle. Call MENUBAR(0) before FREE of the form with the bar.

WARNING: a menu takes the rows from 1 to 2 + its number of items, and does
not scroll.

PICKMENU shows a popup menu on its own, with no form.

```
FUNCTION PICKMENU(ROW AS UBYTE, COLUMN AS UBYTE, TITLE$ AS CONST,
  CHOICES$ AS CONST, START AS UBYTE = 1) AS UBYTE
```

- The box is at ROW and COLUMN in the MENU color, with TITLE$ in its top
  edge. CHOICES$ holds the choices with | between them: "&Open|&Save|E&xit".
- START is the choice selected first.
- PICKMENU returns the choice, 1 for the first, or 0 after Esc. The screen
  under the box is put back.
- The box is 3 columns wider than the longest choice, 4 wider than TITLE$
  when that is wider, and stays off the screen's last column.

WARNING: the box takes the rows from ROW to ROW + 1 + the number of choices,
and does not scroll.

### Dialogs

A dialog is a framed form centered on the screen. It is freed before it
returns, and the screen under it is put back.

```
FUNCTION MSGBOX(TITLE$ AS CONST, LINE1$ AS CONST, LINE2$ AS CONST = "",
  LINE3$ AS CONST = "", BUTTON1$ AS CONST = "&OK",
  BUTTON2$ AS CONST = "") AS UBYTE
FUNCTION YESNO(TITLE$ AS CONST, LINE1$ AS CONST, LINE2$ AS CONST = "",
  LINE3$ AS CONST = "") AS UBYTE
FUNCTION INPUTBOX(TITLE$ AS CONST, PROMPT$ AS CONST, TARGET$,
  WIDTH AS UBYTE, MASK$ AS CONST = "", FLAGS AS UBYTE = 0) AS UBYTE
FUNCTION INPUTBOX2(TITLE$ AS CONST, PROMPT1$ AS CONST, TARGET1$,
  PROMPT2$ AS CONST, TARGET2$, WIDTH AS UBYTE, MASK$ AS CONST = "",
  FLAGS AS UBYTE = 0) AS UBYTE
FUNCTION LISTBOX(TITLE$ AS CONST, ITEMS_AT AS UWORD,
  ITEMS_BANK AS UBYTE, ITEM_LENGTH AS UBYTE, COUNT AS UBYTE,
  ROWS AS UBYTE, FLAGS AS UBYTE = 0) AS UBYTE
```

- MSGBOX shows up to three lines, then BUTTON1$, and BUTTON2$ beside it when
  it is not empty. It returns 1 or 2 for the button pressed, or EV_CANCEL
  for Esc. The form is 6 columns wider than its widest line, title or
  buttons.
- YESNO is MSGBOX with &Yes and &No. It returns 1 for Yes, 0 for No or Esc.
- INPUTBOX shows PROMPT$ over a field that edits TARGET$, then &OK and
  &Cancel. MASK$ and FLAGS are INPUT2's. The focus starts in the field. It
  returns 1 for OK or Enter in the field, 2 for Cancel, or EV_CANCEL for
  Esc. Esc puts back the field's text. TARGET$ keeps what was typed
  otherwise.
- INPUTBOX2 is INPUTBOX with two fields, which line up. Both take WIDTH,
  MASK$ and FLAGS. Enter in the first field moves to the second, and Enter
  in the second is OK.
- LISTBOX shows a list of ROWS rows over &OK and &Cancel. The items and
  FLAGS are LIST's. The focus starts on the first item. It returns the item
  chosen, 1 for the first, for OK or Enter, and 0 for Cancel, Esc, or a
  COUNT of 0.
  With LIST_MULTI, MARKED reads the marks after it returns.

WARNING: with MOST_LISTS lists in use, LISTBOX shows no list, and OK returns
1.

### Drawing

```
SUB BOX(ROW AS UBYTE, COLUMN AS UBYTE, WIDTH AS UBYTE, HEIGHT AS UBYTE,
  STYLE AS ENUM.LINES = SINGLE)
SUB HLINE(ROW AS UBYTE, COLUMN AS UBYTE, LENGTH AS UBYTE,
  STYLE AS ENUM.LINES = SINGLE)
SUB VLINE(ROW AS UBYTE, COLUMN AS UBYTE, LENGTH AS UBYTE,
  STYLE AS ENUM.LINES = SINGLE)
SUB STATUS_LINE(MESSAGE$ AS CONST)
```

- ENUM LINES has SINGLE and DOUBLE, CP437's single and double lines. See
  [[ENUM]].
- BOX draws a box WIDTH by HEIGHT, its top left corner at ROW and COLUMN,
  and clears its inside to spaces. WIDTH and HEIGHT are at least 2. It takes
  the current console color.
- HLINE draws a line across, LENGTH columns. LENGTH is at least 2.
- VLINE draws a line down, LENGTH rows.
- STATUS_LINE clears the screen's last row in the STATUS color and prints
  MESSAGE$ there, cut to fit.

WARNING: a box that ends in the screen's last column moves the cursor to the
next line, and on the last row that scrolls the screen.

### Colors and themes

A theme gives a color to each member of ENUM ROLE, in this order:

```
PAGE, FRAME, TITLE, TEXT, FIELD, FIELD_FOCUS, BUTTON, BUTTON_FOCUS,
HOT_KEY, DISABLED, MENU, MENU_SELECTED, STATUS
```

A color is the background times 16 plus the foreground, as DOS.SET_COLOR
takes it.

```
SUB THEME(KIND AS ENUM.THEMES)
SUB THEME_FILE(FILE_NAME$)
SUB USE_COLOR(WHICH AS ENUM.ROLE)
```

- THEME makes a built-in theme current: DARK, LIGHT or GRAY.
- THEME_FILE reads a theme from a file of up to 13 bytes, one color a role
  in ROLE's order. A role past the file's end takes DARK's color, and so
  does every role when the file cannot be opened.
- USE_COLOR sets the console color to the theme's color for WHICH, for the
  characters written after it.
- Before the first THEME the theme is DARK.

The built-in themes, as background,foreground for each role in order:

```
DARK  0,0 0,12 0,2 0,15 15,0 1,0 12,0 1,0 0,2 0,12 11,1 12,0 11,1
LIGHT 1,1 1,11 1,6 1,0 15,0 12,1 6,12 6,1 1,14 1,12 15,0 6,1 6,1
GRAY  11,0 14,0 14,0 14,1 15,0 1,0 11,1 1,0 0,2 14,12 12,1 14,1 12,0
```

### Keys

- Tab, Down and Enter move the focus to the next control. Shift+Tab and Up
  move it to the one before. The focus wraps and skips each SAY.
- Enter on a CBO opens its list. Enter on a button presses it.
- An & in a button's caption marks the letter after it. "&Save" draws
  < Save > with its S in the HOT_KEY color, and Alt+S presses it from any
  control of the form.
- F10 opens the first menu of the bar. Alt with a menu's & letter opens that
  menu.
- In a menu, Up and Down move through the items, and Left and Right open the
  menu before or after, all wrapping. Enter or an item's hot letter chooses
  the item. Esc closes the menu.
- In PICKMENU, Up and Down move through the choices, wrapping. Enter or a
  choice's hot letter chooses.

### Size

The bytes of each region, from pysyb's REGION lines. The test programs also
hold their own test code. GUIDEMO is src/utils/guidemo/GUIDEMO.SYB.

```
Program   Uses                 File    Rgn 1  Rgn 2  Rgn 3  Rgn 4
GUIEDIT   INPUT2               3422    2314
GUIFORM   forms, no controls   3059    1475    271
GUISHOW   fields and SHOW      8559    6411    349     44
GUICBO    a CBO                9539    6457   1174    451
GUIMENU   menus               10475    6575   2312    451
GUIDLG    MSGBOX, YESNO       10216    6748   1408    451
GUIMEMO   a memo              12014    6705    596     44   2231
GUILBOX   LISTBOX             12099    6873   1322   2202
GUIPMENU  PICKMENU, no SHOW    3128     418   1166    407
GUIDEMO   every part          42133    8094   5440   7443   2263
```

- The library's code runs from region 1. A CBO's list, the menus and the
  dialogs run from region 2, the lists from region 3 beside VERA.SYI, and
  the memo from region 4. See [[Code in RAM banks]].
- Region 3 holds VERA.SYI's routines. 44 bytes of it is VERA.PUT_CELL, which
  STATUS_LINE calls.
- A region holds 8192 bytes. Region 4's code and data end below $B800, 6144
  bytes.
- Low RAM, 38655 bytes from $0801 to $9EFF, holds a 9-byte gate and a
  10-byte loader call for each region, and a 7-byte veneer on the caller's
  side for each SUB called across a region's edge.
- A CBO's list, a menu and a dialog save the screen under them on VERA.SYI's
  stack, and put it back when they close. When the stack has no room for a
  CBO's list, a menu or PICKMENU's box, it is cleared in its place and the
  next SHOW draws the form again.

### Example

```
#INCLUDE "KEYS.SYI"
#INCLUDE "VERA.SYI"
#INCLUDE "GUI.SYI"
CONST SIZES$ = "Small|Medium|Large"
DIM PERSON_NAME AS STRING * 24, BOLD AS UBYTE, TEXT_SIZE AS UBYTE
DIM FORM AS UBYTE, RESULT AS UBYTE
GUI.THEME(GRAY)
FORM = GUI.CREATEFORM("Order", GUI.CENTER, GUI.CENTER, 44, 11, GUI.FRAMED)
GUI.STARTSECTION(FORM, "Style", GUI.FRAMED)
GUI.SAYGET(GUI.AUTO, GUI.AUTO, "Name", PERSON_NAME, 24, "", GUI.PROPER)
GUI.CHECK(GUI.AUTO, GUI.AUTO, "Bold", @BOLD)
GUI.RADIO(GUI.AUTO, GUI.AUTO, "Size", SIZES$, @TEXT_SIZE)
GUI.ENDSECTION()
GUI.BUTTON(8, 12, "&OK", 1)
GUI.BUTTON(8, 21, "&Cancel", 2)
RESULT = GUI.SHOW(FORM)
GUI.FREE(FORM)
IF RESULT = 1 THEN GUI.STATUS_LINE("Saved.")
```

Alt+O or Enter on OK makes SHOW return 1. Esc returns EV_CANCEL.

## The DB library

DB.SYI, in lib/, reads and writes tables and their indexes through the
6502DOS call db. Its names are in the namespace DB.

- DB.SYI needs DOS.SYI before it. See [[Including files]].
- A table is a .DB file of records, each with the same fields. An index is a
  .IDX file that keeps a table's records in the order of a key.
- Records and fields count from 1.
- Each routine sets DOS.ERROR: 0 when it succeeds, else an error number.
- A field holds text. GET returns it with its padding: a C field's spaces
  after the text, an N field's spaces before it.

### Tables

```
FUNCTION OPEN_TABLE(PATH AS STRING) AS UBYTE
FUNCTION CREATE(PATH AS STRING, TABLE AS UWORD, COUNT AS UBYTE) AS UBYTE
SUB DEFINE(TABLE AS UWORD, NUMBER AS UBYTE, NAME AS STRING,
  KIND AS STRING, LENGTH AS UBYTE, DECIMALS AS UBYTE)
SUB CLOSE_TABLE()
```

- An open table takes a RAM bank, its workspace. OPEN_TABLE and CREATE
  return the workspace and set DB.WORKSPACE to it. On an error they return
  0, and DB.WORKSPACE stays.
- Each other routine works on the table in DB.WORKSPACE. A program with two
  tables open sets DB.WORKSPACE to switch between them.
- OPEN_TABLE opens the table PATH, with no record current. A file that is
  not a table gives error 11.
- DEFINE fills entry NUMBER of the field table at TABLE. The field table
  holds DB.FIELD_SIZE (16) bytes a field.
- NAME is 1 to 10 characters: A to Z, 0 to 9 and _, in capitals. KIND is
  "C", "N", "L" or "D". DECIMALS is for an N field, else 0.
- The lengths: C 1 to 254, N 1 to 10, L 1, D 8. An L field holds T, F or ?.
  A D field holds YYYYMMDD.
- CREATE makes the table PATH with the COUNT fields of the field table at
  TABLE, and opens it with no records. A file PATH is emptied. A table has
  1 to 32 fields. A field of length 0, or a record past 1000 bytes, gives
  error 13.
- CLOSE_TABLE closes the table and its indexes, frees its workspace and sets
  DB.WORKSPACE to 0.

### Fields

```
FUNCTION RECORD_COUNT() AS UWORD
FUNCTION FIELD_COUNT() AS UBYTE
FUNCTION FIELD_NAME(N AS UBYTE) AS STRING
FUNCTION FIELD_TYPE(N AS UBYTE) AS ENUM.FIELD_KIND
FUNCTION FIELD_LENGTH(N AS UBYTE) AS UBYTE
FUNCTION FIELD_DECIMALS(N AS UBYTE) AS UBYTE
FUNCTION FIELD_NUMBER(NAME AS STRING) AS UBYTE
```

- FIELD_TYPE returns a member of ENUM DB.FIELD_KIND: CHARACTER, NUMBER,
  LOGICAL or DATE. Each member is its type's letter in ASCII, so
  CHR$(DB.FIELD_TYPE(N)) gives "C", "N", "L" or "D".
- FIELD_TYPE returns NONE, 0, for field 0, and NONE with error 13 for a field
  past the last.
- FIELD_NAME returns "" for field 0, and "" with error 13 for a field past the
  last.
- FIELD_NUMBER returns the number of the field NAME, in any case, or 0.

### Records

```
SUB GO(RECORD AS UWORD)
FUNCTION GET(N AS UBYTE) AS STRING
SUB PUT(N AS UBYTE, TEXT AS STRING)
FUNCTION APPEND() AS UWORD
SUB WRITE_RECORD()
SUB DELETE()
SUB RECALL()
FUNCTION PACK() AS UWORD
```

- GO makes RECORD current. A record outside 1 to RECORD_COUNT gives error
  13.
- GET returns the text of field N of the current record.
- PUT sets field N of the current record to TEXT, padded with spaces:
  right-aligned in an N field, else left-aligned. Text longer than the field
  gives error 13.
- APPEND makes a new blank record current and returns its number, 0 on an
  error. The first WRITE_RECORD adds it to the table.
- DELETE marks the current record deleted. RECALL clears the mark.
- PUT, DELETE and RECALL change the record in the workspace only.
  WRITE_RECORD writes it to the table, and its keys to the open indexes. A
  key already in a unique index gives error 13 and writes nothing.
- A deleted record stays in the table until PACK. GO and the moves still
  reach it. DB.DELETED is 1 when the current record is deleted, else 0. GO,
  the moves, DELETE and RECALL set it.
- GET, PUT, DELETE, RECALL and WRITE_RECORD with no record current give
  error 13.
- PACK removes the deleted records, builds the open indexes again, and
  returns the count of records left. No record is current after it. A
  failed PACK leaves no table in the workspace. CLOSE_TABLE still frees it.

### Indexes

```
FUNCTION INDEX_CREATE(PATH AS STRING, KEYS AS STRING,
  UNIQUE AS UBYTE) AS UBYTE
FUNCTION INDEX_OPEN(PATH AS STRING) AS UBYTE
SUB INDEX_CLOSE(SLOT AS UBYTE)
SUB ORDER(SLOT AS UBYTE)
FUNCTION FIND(KEY AS STRING) AS UWORD
FUNCTION FIRST_RECORD() AS UWORD
FUNCTION LAST_RECORD() AS UWORD
FUNCTION NEXT_RECORD() AS UWORD
FUNCTION PREVIOUS_RECORD() AS UWORD
```

- A table has at most 3 indexes open, in slots 0 to 2. A fourth gives error
  4.
- INDEX_CREATE builds the index PATH from every record, on KEYS: 1 to 4
  field names joined by +, in any case, as "CITY+NAME". UNIQUE 1 refuses two
  records with one key. The index opens and becomes the order. It returns
  the slot.
- A name in KEYS that is not a field, or a fifth name, gives error 13.
- INDEX_OPEN opens the index PATH and returns its slot. The order stays. An
  index on another table's fields gives error 11.
- INDEX_CREATE and INDEX_OPEN return DB.RECORD_ORDER (255) on an error.
- INDEX_CLOSE closes the index in SLOT. When it was the order, the order
  becomes the records' order in the file.
- ORDER makes the index in SLOT the order. DB.RECORD_ORDER as SLOT makes it
  the records' order in the file. No record of the order is current after
  it.
- FIRST_RECORD, LAST_RECORD, NEXT_RECORD and PREVIOUS_RECORD make a record
  of the order current and return it, 0 when there is none. With no record
  of the order current, NEXT_RECORD gives the first and PREVIOUS_RECORD the
  last.
- FIND makes current the first record whose key starts with KEY, else the
  first key above KEY, and returns it. Error 2 means its key does not start
  with KEY. FIND returns 0 when no key is at or above KEY. FIND in the
  records' order gives error 13.
- A key is the text of its fields, joined, cut to 100 bytes. Keys compare
  byte by byte.
- An N field enters a key rewritten, so that it sorts as a number. A KEY
  for FIND on an N field must be in the rewritten form: each space and the
  . become 0, so 12.50 in a field of 8 is 00012050.

### Example

```
#INCLUDE "DOS.SYI"
#INCLUDE "DB.SYI"
DIM FIELDS(32) AS UBYTE, PEOPLE AS UBYTE, RECORD AS UWORD
DB.DEFINE(@FIELDS, 1, "NAME", "C", 10, 0)
DB.DEFINE(@FIELDS, 2, "AGE", "N", 3, 0)
PEOPLE = DB.CREATE("PEOPLE.DB", @FIELDS, 2)
RECORD = DB.APPEND()
DB.PUT(1, "ZOE")
DB.PUT(2, "30")
DB.WRITE_RECORD()
RECORD = DB.APPEND()
DB.PUT(1, "AMY")
DB.PUT(2, "25")
DB.WRITE_RECORD()
DB.INDEX_CREATE("NAME.IDX", "NAME", 0)
RECORD = DB.FIRST_RECORD()
DO WHILE RECORD <> 0
  PRINT RECORD; " "; DB.GET(1); DB.GET(2)
  RECORD = DB.NEXT_RECORD()
LOOP
DB.CLOSE_TABLE()
```

The loop prints record 2, AMY, then record 1, ZOE.

## The float library

FLOAT.SYI, in lib/, works on numbers in MSBASIC's 5-byte float through the
6502DOS call fp. Its names are in the namespace FP.

- FLOAT.SYI needs DOS.SYI before it. See [[Including files]].
- A value is FP.SIZE (5) bytes at an address. DIM a UBYTE array of FP.SIZE
  and pass its AddrOf. See [[Pointers]].
- A value holds about 9 significant digits.
- Each routine sets DOS.ERROR: 0 when it succeeds, else 13 for text that is
  not a number, an overflow, a division by 0, or a value past a LONG.

```
FUNCTION FROM_TEXT(TARGET AS UWORD, TEXT AS STRING) AS UBYTE
FUNCTION TO_TEXT(SOURCE AS UWORD) AS STRING
FUNCTION FIXED(SOURCE AS UWORD, DECIMALS AS UBYTE) AS STRING
SUB ADD(TARGET AS UWORD, SOURCE AS UWORD)
SUB SUBTRACT(TARGET AS UWORD, SOURCE AS UWORD)
SUB MULTIPLY(TARGET AS UWORD, SOURCE AS UWORD)
SUB DIVIDE(TARGET AS UWORD, SOURCE AS UWORD)
FUNCTION COMPARE(FIRST AS UWORD, SECOND AS UWORD) AS BYTE
SUB FLOOR(TARGET AS UWORD)
SUB FROM_LONG(TARGET AS UWORD, VALUE AS LONG)
FUNCTION TO_LONG(SOURCE AS UWORD) AS LONG
```

- FROM_TEXT reads the number in TEXT, after any spaces, into TARGET. It
  returns the characters read, with the spaces, and stops at the first
  character that is not part of the number. Text with no number gives 0 and
  error 13.
- TO_TEXT returns the value as text, at most 16 characters: 12.5, -3, 1E+10.
  A value from 0 to 1 has no 0 before the point: .5.
- FIXED returns the value with DECIMALS digits after the point, 0 to 9,
  rounded: 0.67, -3.0, 1235. A value of 2^31 or more after the scaling, or
  DECIMALS past 9, gives "" and error 13.
- ADD, SUBTRACT, MULTIPLY and DIVIDE change TARGET: TARGET = TARGET op
  SOURCE. A division by 0 gives error 13 and leaves TARGET as it was.
- COMPARE returns -1 when FIRST is less than SECOND, 0 when equal, else 1.
- FLOOR and TO_LONG round down: -2.5 gives -3. TO_LONG gives 0 and error 13
  for a value past a LONG.
- TO_TEXT and FIXED return DOS.CALL_TEXT. Copy the text before the next call
  that returns it.
- Trap: FROM_TEXT skips spaces inside a number, so "1 2" reads as 12.

### Example

```
#INCLUDE "DOS.SYI"
#INCLUDE "FLOAT.SYI"
DIM PRICE(FP.SIZE) AS UBYTE, COUNT(FP.SIZE) AS UBYTE
FP.FROM_TEXT(AddrOf(PRICE), "12.5")
FP.FROM_LONG(AddrOf(COUNT), 3)
FP.MULTIPLY(AddrOf(PRICE), AddrOf(COUNT))
PRINT FP.TO_TEXT(AddrOf(PRICE)); " "; FP.FIXED(AddrOf(PRICE), 2)
```

This prints 37.5 37.50.

## The VERA library

VERA.SYI, in lib/, reads and writes the text screen in VERA, keeps a stack of
saved screen boxes in VRAM, and runs the 6502DOS calls vera (61) and gfx (62)
for VRAM, sprites, the palette, the mouse, the game pads, the screens and
drawing. Its names are in the namespace VERA.

- VERA.SYI needs no other include. See [[Including files]].
- Its code runs from region 3. A SUB or FUNCTION adds bytes only when called.
  See [[Code in RAM banks]].
- ROW and COLUMN count from 0 at the screen's top left. A color on the text
  screen is the background times 16 plus the foreground.
- A VRAM address is a ULONG, 0 to $1FFFF. A sprite is 0 to 127.

### The text screen

```
FUNCTION GET_CELL(ROW AS UBYTE, COLUMN AS UBYTE) AS UWORD
SUB PUT_CELL(ROW AS UBYTE, COLUMN AS UBYTE, CHARACTER AS UBYTE,
             COLOR AS UBYTE)
SUB PRINTAT(ROW AS UBYTE, COLUMN AS UBYTE, TEXT$ AS CONST, COLOR AS UBYTE)
SUB FILL(ROW AS UBYTE, COLUMN AS UBYTE, WIDTH AS UBYTE, HEIGHT AS UBYTE,
         CHARACTER AS UBYTE, COLOR AS UBYTE)
FUNCTION SAVE_RECT(ROW AS UBYTE, COLUMN AS UBYTE, WIDTH AS UBYTE,
                   HEIGHT AS UBYTE) AS UBYTE
SUB RESTORE_RECT()
FUNCTION MAP_TOP() AS UBYTE
```

- GET_CELL returns the cell's character in the low byte and its color in the
  high byte.
- PUT_CELL, PRINTAT and FILL do not move the console's cursor. PRINTAT writes
  no cell past column 127. FILL with a WIDTH or HEIGHT of 1 draws a line;
  WIDTH 0 or over 127, or HEIGHT 0, draws nothing.
- SAVE_RECT pushes the box onto the stack and returns 1. It returns 0, with
  nothing pushed, when WIDTH or HEIGHT is 0, WIDTH is over 127, or the stack
  has no room for 2 bytes a cell and 6 more.
- RESTORE_RECT pops the last box and writes it back where it was. An empty
  stack does nothing.
- MAP_TOP returns the map row of screen row 0.
- The stack lies in VRAM from the end of the bitmap to $0FFFF: from $00000 on
  screen 0, from $09600 on screens 1 and 2, from $0FA00 on screen 3. SCREEN
  empties it.

### VRAM, sprites and the palette

```
FUNCTION VPEEK(ADDRESS AS ULONG) AS UBYTE
SUB VPOKE(ADDRESS AS ULONG, VALUE AS UBYTE)
SUB VMEMSET(ADDRESS AS ULONG, VALUE AS UBYTE, COUNT AS UWORD)
SUB MEMCPYMV(SOURCE AS UWORD, ADDRESS AS ULONG, COUNT AS UWORD)
SUB MEMCPYVM(ADDRESS AS ULONG, TARGET AS UWORD, COUNT AS UWORD)
FUNCTION VLOAD(HANDLE AS UWORD, ADDRESS AS ULONG, COUNT AS UWORD) AS UWORD
SUB SPRITE_SET(SPRITE AS UBYTE, FIELD AS ENUM.SPRITE_FIELD, VALUE AS UBYTE)
SUB SPRITE_MOVE(SPRITE AS UBYTE, LEFT AS WORD, TOP AS WORD)
SUB SPRITE_SHAPE(SPRITE AS UBYTE, SHAPE AS UWORD)
FUNCTION SPRITE_HITS() AS UBYTE
SUB CLEAR_HITS()
SUB PALETTE(ENTRY AS UBYTE, COLOR AS UWORD)
```

- A COUNT of 0 writes or copies none. MEMCPYMV copies RAM to VRAM, MEMCPYVM
  VRAM to RAM.
- VLOAD reads up to COUNT bytes of the open file HANDLE into VRAM and returns
  the bytes read, fewer at the end of the file. It sets VERA.ERROR: 0, or the
  DOS error number of the read. HANDLE must be a file, not a device.
- SPRITE_SET sets one field of the sprite; its other fields stay. The fields
  are ENUM SPRITE_FIELD: DEPTH 0 hides the sprite, 1 to 3 put it behind layer
  0, between the layers, and in front; FLIP bit 0 across, bit 1 down; MASK the
  collision groups, 0 to 15; PALETTE the palette offset, 0 to 15; WIDTH and
  HEIGHT 0 for 8 pixels to 3 for 64; MODE 0 for 4 bits a pixel, 1 for 8.
- SPRITE_MOVE puts the sprite's top left at LEFT and TOP, in pixels.
- SPRITE_SHAPE points the sprite at the shape at VRAM address SHAPE times 32.
  The mode stays.
- SPRITE_HITS returns the collision groups hit since the last CLEAR_HITS, in
  bits 0 to 3.
- PALETTE sets an entry to COLOR, $0RGB.

### The mouse and the game pads

```
SUB MOUSE(MODE AS UBYTE, WIDTH AS UWORD, HEIGHT AS UWORD)
SUB MOUSE_READ()
FUNCTION JOY(PAD AS UBYTE) AS UWORD
```

- MOUSE turns the mouse off with MODE 0. MODE 1 turns it on with an arrow in
  sprite 0, MODE 2 with the picture that sprite 0 has. The pointer moves over
  WIDTH by HEIGHT pixels, 0 for the screen's, and starts in the middle. It
  follows the mouse by itself.
- SCREEN leaves the pointer's range as it was. Call MOUSE again after it.
- MOUSE_READ sets VERA.MOUSE_X and VERA.MOUSE_Y, the pointer's pixel;
  VERA.MOUSE_BUTTONS, 1 for the left button held, 2 for the right and 4 for
  the middle, added; and VERA.MOUSE_WHEEL, the wheel's steps since the last
  MOUSE_READ, below 0 away from the user.
- JOY returns the buttons held on game pad PAD, 1 to 4, a bit for each. The
  constants are VERA.JOY_RIGHT, JOY_LEFT, JOY_DOWN, JOY_UP, JOY_START,
  JOY_SELECT, JOY_Y, JOY_B, JOY_R, JOY_L, JOY_X and JOY_A. An NES pad has only
  the first eight: its A is JOY_B, and its B is JOY_Y.
- MOUSE and JOY set VERA.ERROR: 0, or 21 when there is no mouse or no such
  pad. JOY then returns 0.
- x16emu gives the X16 the first game pad of the PC only with its switch
  -joy1, and -joy2 to -joy4 for more. The release's RUN.BAT has all four.

```
#INCLUDE "VERA.SYI"
DIM HELD AS UWORD
DO
  HELD = VERA.JOY(1)
  IF VERA.ERROR THEN
    PRINT "No pad"
    END
  ENDIF
  IF HELD AND VERA.JOY_LEFT THEN PRINT "Left"
LOOP UNTIL HELD AND VERA.JOY_START
```

### Screens and drawing

```
SUB SCREEN(MODE AS UBYTE)
SUB CLEAR(COLOR AS UBYTE)
SUB PSET(X AS UWORD, Y AS UBYTE, COLOR AS UBYTE)
FUNCTION POINT(X AS UWORD, Y AS UBYTE) AS UBYTE
SUB LINE(X1 AS UWORD, Y1 AS UBYTE, X2 AS UWORD, Y2 AS UBYTE, COLOR AS UBYTE)
SUB FRAME(X1 AS UWORD, Y1 AS UBYTE, X2 AS UWORD, Y2 AS UBYTE,
          COLOR AS UBYTE)
SUB RECT(X1 AS UWORD, Y1 AS UBYTE, X2 AS UWORD, Y2 AS UBYTE, COLOR AS UBYTE)
SUB CIRCLE(X AS UWORD, Y AS UBYTE, RADIUS AS UBYTE, COLOR AS UBYTE)
SUB CHAR(X AS UWORD, Y AS UBYTE, CHARACTER AS UBYTE, COLOR AS UBYTE)
```

- SCREEN 0 shows the 80 by 30 text alone. Screens 1 to 3 show the text over a
  bitmap: screen 1 is 640 by 240 pixels of 4 colors, screen 2 320 by 240 of
  16, screen 3 320 by 200 of 256. SCREEN clears the text, puts the cursor
  home, clears the bitmap to color 0 and empties the stack of saved boxes.
- X counts from 0 at the left, Y from 0 at the top. COLOR is 0 to 3 on screen
  1, 0 to 15 on screen 2, 0 to 255 on screen 3.
- A shape lies wholly on the bitmap. Screen 0 is out of the drawing routines'
  contract.
- CLEAR sets the whole bitmap to COLOR.
- LINE includes both ends. FRAME draws the edge of the box, RECT fills it;
  for both, X2 is not below X1 and Y2 not below Y1.
- CIRCLE of radius 0 is one pixel.
- CHAR draws the 8 by 8 glyph of CHARACTER from the font in use, its top
  left at X and Y. The glyph's clear pixels keep the bitmap.

### Example

```
#INCLUDE "VERA.SYI"
VERA.SCREEN(2)
VERA.RECT(0, 0, 319, 239, 1)
VERA.CIRCLE(160, 120, 50, 14)
VERA.CHAR(8, 8, 65, 15)
PRINT VERA.POINT(160, 70)
```

This fills screen 2 with color 1, draws a circle in color 14 and an A in color
15, then prints 14, the color of the circle's top pixel. [[GFXDEMO.SYB]] draws
more.

# The compiler

## Compiling

pysyb, the compiler, runs on the PC. Run it from the SYSBAS folder with one
source file:

```
python pysyb/pysyb.py HELLO.SYB -I ../lib
```

- -I FOLDER adds an include folder. It may be given more than once. lib/ at the
  repo root holds BANK.SYI, CONS.SYI, DB.SYI, DOS.SYI, FLOAT.SYI, GUI.SYI,
  HEAP.SYI, INI.SYI, KEYS.SYI, PICKFILE.SYI, STR.SYI and VERA.SYI. See
  [[Including files]].
- -o FOLDER is the folder of the PRG. The folder must exist. The default is
  the source's folder.
- --result FILE writes the result line to FILE as well.
- --keep-subs keeps every SUB and FUNCTION, as #KEEP ALL does.
- --keep-vars keeps every global variable, array and string literal.
- A relative folder is from the current folder.
- Any other option, or a count of sources other than one, prints the usage and
  exits with status 1.

The PRG is named after the source, in capitals: hello.syb writes HELLO.PRG.

### Output

pysyb prints the compiler's screen lines, then one result line. The screen
lines start with SysBAS 0.1 and COMPILING NAME.SYB.

- On success it prints NAME.PRG and its size, then OK,NAME.PRG,size. The size
  is the bytes of the file. The exit status is 0.
- The SUBs and FUNCTIONs that the main program never reaches are left out of
  the PRG. The result line then gets REMOVED n SUBS m BYTES, n the count and m
  the bytes saved.
- The global variables and arrays that no code names get no room. The result
  line then gets REMOVED n VARS m BYTES. m counts the variables and the array
  space.
- The string literals that no code names are left out. The result line then
  gets REMOVED n STRINGS m BYTES.
- The IF parts that a constant condition never runs are left out. The result
  line then gets REMOVED n BRANCHES m BYTES.
- With #ROMBANKS it prints ROM BANK a n BYTES, ROM BANK b m BYTES, and with a
  third bank ROM BANK c k BYTES: the bytes each bank uses. The result line
  gets SECOND NAME.PR2 size after the size, then THIRD NAME.PR3 size with a
  third bank.
- With #REGION_SLOT it prints REGION s: n BYTES, d OF DATA, r OF RUNTIME, m
  FREE for each region, s its slot. The result line gets REGION s n BYTES for
  each, after the size.
- On an error it prints ?MESSAGE IN N and the source line, then
  ERROR,N,MESSAGE. N is the line number. The exit status is 1. The first error
  stops the compile.

### Limits

- PROGRAM TOO BIG: the variables and the array space end past $9EFF, or the
  code from its start address passes $FFFF. A SUB, or the main code between
  two SUBs, past 64 KB of code stops it too. The images of the regions do not
  count: see [[Code in RAM banks]].
- OUT OF RAM BANKS: the compiler keeps its tables, its code and its fixups in
  8 KB RAM banks, as on a 2 MB X16, and has used all 254.
- TOO MANY NAMES: the program and its includes declare more than 4080 names.
  The parameters, locals and hidden temps of each SUB count.

See [[Including files]], [[Errors]].

## Including files

#INCLUDE "NAME" compiles the file NAME in place of its line. The compiler reads
NAME, then the lines after the #INCLUDE.

```
' TOOLS.SYI holds FUNCTION TWICE(N AS UBYTE) AS UWORD
#INCLUDE "TOOLS.SYI"
PRINT TWICE(21)
```

- The compiler looks for NAME in the source's folder, then in each -I folder
  in the order given. See [[Compiling]].
- A file that is not found stops the compile with FILE NOT FOUND: NAME. An
  empty file counts as not found.
- An included file cannot include another file. A #INCLUDE in one stops the
  compile with #INCLUDE IN AN INCLUDED FILE. The program includes what a
  library needs, before the library.
- An error in an included file reports the line of the #INCLUDE, with the file
  name and its own line: SYNTAX ERROR (LIB.SYI 2).

The libraries in lib/ need these before them:

- BANK.SYI, DB.SYI, FLOAT.SYI, HEAP.SYI and INI.SYI: DOS.SYI. See
  [[The DB library]], [[The float library]].
- GUI.SYI: KEYS.SYI and VERA.SYI. See [[The GUI library]].
- PICKFILE.SYI: KEYS.SYI, DOS.SYI, BANK.SYI, VERA.SYI and GUI.SYI.
- CONS.SYI, DOS.SYI, KEYS.SYI, STR.SYI and VERA.SYI: none.

```
#INCLUDE "KEYS.SYI"
#INCLUDE "DOS.SYI"
#INCLUDE "BANK.SYI"
#INCLUDE "VERA.SYI"
#INCLUDE "GUI.SYI"
#INCLUDE "PICKFILE.SYI"
```

See [[Strings]], [[Subroutines]].

## Targets

pysyb, the compiler on the PC, makes a program for 6502DOS. The program calls
the 6502DOS API in place of the KERNAL, and does not run on the stock X16 ROM.

```
python pysyb/pysyb.py HELLO.SYB
```

On 6502DOS:

- A handle is a 6502DOS handle. Handles 0, 1 and 2 are standard input,
  output and error. PRINT #1 writes to standard output, and READ and INPUT #
  read handle 0.
- PRINT writes to standard output. PRINT and PRINT # end a line with CR LF.
- INPUT and LINPUT read a line of up to 80 characters with 6502DOS's line
  editor.
- The screen stays in CP437. The start and the end do not change the
  character set.
- END returns to the program that ran this one, with the exit code after END,
  or 0. A run-time error returns 255.
- At its start the program gives 6502DOS the page where its variables end.
  When it runs another program, 6502DOS saves its RAM only up to that page.
  RAM above it, written with POKE or ContentsAt, is lost then.

See [[Files]], [[INPUT and LINPUT]], [[END]].

## Placing the code and the variables

#ORG address puts the code at the address. #DATA address puts the string
literals, then the variables, then the array space, at the address, outside
the file. A program for ROM takes both.

```
#ORG $C000
#DATA $0801
DIM COUNT AS UWORD
COUNT = COUNT + 1
```

- With #ORG the file holds the code with no load address.
- With #DATA the start of the program copies the string literals from the file
  to the address, and sets the variables and the array space to 0. Without it
  the literals and the variables are in the file, and the array space follows
  them.
- Trap: on 6502DOS the kernel runs in ROM bank 0 or 1, and reads an address
  from $C000 up in its own bank. A program in another ROM bank needs #DATA, so
  PRINT, OPEN and DOS.EXEC get their literals from RAM.
- The run-time library's own variables follow the array space.
- Each holds for the whole source, wherever it stands. A second #ORG stops the
  compile with #ORG TWICE, a second #DATA with #DATA TWICE.
- Code past $FFFF stops the compile with PROGRAM TOO BIG. Variables or array
  space that meet the code stop it with #DATA OVERLAPS THE CODE.

See [[Targets]], [[Compiling]], [[Two or three ROM banks]].

## Two or three ROM banks

#ROMBANKS first, second [, third] [, name] splits a program for ROM across two
or three ROM banks. It needs #ORG and #DATA. The program runs from ROM bank
first at the #ORG address. The SUBs at its tail run from ROM bank second, then
third, at the same address.

```
#ORG $C000
#DATA $0801
#ROMBANKS 6, 7, 8
```

- The compile moves the fewest SUBs at the tail, in code order, that let the
  first bank fit. Of those, the second bank keeps the most it can hold, and
  the third takes the rest.
- name, a SUB or FUNCTION, moves name and each SUB after it, and more before
  it when the first bank needs.
- The first bank holds the main code, the SUBs not moved, the startup and the
  string literals. Each bank holds its own copy of the run-time routines its
  code calls.
- NAME.PRG holds the first bank, NAME.PR2 the second, NAME.PR3 the third.
  Each file runs from the #ORG address to $FFA0, filled with $FF, and ends
  with the 43-byte bank switch T_FAR at $FF75. T_FAR has an entry for each
  bank, at $FF75, $FF7C and $FF83. The ROM build adds the IRQ entry and the
  vectors from $FFA0.
- A call to a SUB in another bank goes through a 7-byte veneer, one for each
  SUB and calling bank. T_FAR selects the SUB's bank, calls it, and selects
  the caller's bank again. It keeps X and returns A, Y and C.
- The banks are 0 to 255 and differ. #ROMBANKS is given once: a second stops
  the compile with #ROMBANKS TWICE.

### Errors in ROM banks

Without #ORG and #DATA the compile stops with #ROMBANKS NEEDS #ORG AND #DATA.
#ORG PAST THE ROM BANK when #ORG is $FF75 or more. #ROMBANKS SUB NOT FOUND
when name is not a SUB left in. GOTO ACROSS ROM BANKS and JUMP ACROSS ROM
BANKS for a jump other than a SUB call into another bank. PROGRAM TOO BIG FOR
TWO ROM BANKS or PROGRAM TOO BIG FOR THREE ROM BANKS when the code does not
fit. ROM BANK FULL.

See [[Placing the code and the variables]], [[Code in RAM banks]].

## Code in RAM banks

#REGION_SLOT n puts the SUBs and FUNCTIONs after it in region n, which runs
from a RAM bank of its own at $A000. n is 1 to 63. After #REGION_SLOT 0 they
stay in low RAM. The main program stays in low RAM.

```
#REGION_SLOT 1
SUB SHOW(N AS UWORD)
  PRINT N * 3
END SUB
#REGION_SLOT 0
SHOW(14)
```

- At its start the program takes a free RAM bank for each region and copies
  the region there from the file. No free bank stops it with OUT OF MEMORY,
  and a fault reading the file with LOAD ERROR. The banks are freed when the
  program ends.

### Calls and memory in regions

- A call between low RAM and a region, or between two regions, goes through
  the kernel's bank_call, which selects the caller's bank again after. It
  takes about 145 cycles. A call within a region is a JSR.
- A string literal, a global variable or a run-time routine that only one
  region's code names moves into that region. The rest, the locals and the
  temps stay in low RAM.
- A STRING argument passes the address of the caller's string. In a call from
  a SUB of a region to a SUB outside that region, a literal or a global that
  the argument names stays in low RAM. So does one passed to a SUB of the same
  region that passes the parameter on with no copy, to a SUB outside the
  region or to another such SUB.
- A region holds 8192 bytes. The file holds each region's image after the
  variables. The file may pass $9EFF: the start of the program reads the rest
  of the images from the file.
- An included file starts in its includer's slot, and the includer's slot
  holds again after it.
- A run-time error in a region prints the bank with the address:
  ?DIVISION BY ZERO ERROR AT $07:A06E.
- Low RAM: 147 bytes for the loader, 19 for each region, 7 for each SUB called
  across from each side, and the run-time error routine.
- Trap: a WORD that holds the @ of a variable moved into a region points into
  that region's bank. Passed out of the region, it reads the wrong bank.
- @ of a SUB in a region is the address of its veneer in low RAM. See
  [[Pointers to SUBs]].

### REGION_BYTES

REGION_BYTES(n) gives the bytes of the region of slot n as a UWORD, the figure
of the compile's REGION n: m BYTES line. REGION_BYTES(0) gives the bytes of all
the regions together. A slot no region uses gives 0.

```
#REGION_SLOT 1
SUB SHOW(N AS UWORD)
  PRINT N * 3
END SUB
#REGION_SLOT 0
SHOW(14)
PRINT REGION_BYTES(1); REGION_BYTES(0)
```

- n is a number, 0 to 63. A CONST or any other n stops the compile with
  REGION_BYTES NEEDS 0 TO 63.
- The link writes the value into the code: 4 bytes, LDA # and LDY #. It
  works in low RAM and in a region.
- The value is not a constant to the compiler, so it is not folded.

### Errors in regions

- RAM BANK WRITE IN A REGION: a SUB of a region writes $00, by a store to
  address 0 or an ASM write to $00.
- GOTO ACROSS THE REGION, JUMP ACROSS THE REGION: a jump other than a SUB
  call goes across an edge.
- REGION n FULL: region n passes 8192 bytes.
- #REGION_SLOT IS 0 TO 63.
- #REGION_SLOT WITH #ORG, #DATA OR #ROMBANKS: a region in a program for ROM.

See [[Subroutines]], [[Two or three ROM banks]].

## Options

Options are switches of pysyb, the statements ERRORS ON and ERRORS OFF, and
lines of the source that start with #. For the switches see [[Compiling]], and
for the statements [[ERRORS ON and OFF]].

The # lines:

- #INCLUDE "NAME" compiles another file in its place. See [[Including files]].
- #KEEP keeps SUBs that the program does not call.
- #ORG address and #DATA address place the code and the variables. See
  [[Placing the code and the variables]].
- #STRINGFILE "path" puts the string literals in a file of their own.
- #ROMBANKS first, second [, third] [, name] splits a program for ROM. See
  [[Two or three ROM banks]].
- #REGION_SLOT n puts the SUBs after it in a RAM bank. See
  [[Code in RAM banks]].

#ORG, #DATA, #STRINGFILE and #ROMBANKS stand once each, and hold for the whole
source wherever they are. Any other word after # stops the compile with SYNTAX
ERROR.

### #KEEP

The compiler leaves out each SUB and FUNCTION that the main program never
reaches. #KEEP keeps them.

```
#KEEP SHOW
SUB SHOW()
  PRINT "SHOW"
END SUB
#KEEP
SUB HELPER()
  PRINT "HELPER"
END SUB
#ENDKEEP
```

- #KEEP NAME, NAME keeps each SUB or FUNCTION named, and the SUBs it calls. The
  line may stand before or after the SUB.
- #KEEP alone keeps each SUB from there to #ENDKEEP.
- #KEEP ALL keeps every SUB, as the switch --keep-subs does.
- Errors: NOT A SUB: name, UNDECLARED NAME name, #KEEP INSIDE #KEEP, #KEEP
  WITHOUT #ENDKEEP at the line of the #KEEP, and #ENDKEEP WITHOUT #KEEP.

### #STRINGFILE

#STRINGFILE "path" writes the string literals to a file, not into the program.
The program reads that file from path when it starts. It needs #DATA.

```
#ORG $C000
#DATA $0801
#STRINGFILE "C:\sys\GAME.STR"
```

- The compile writes GAME.STR, the last part of path, to the folder of the PRG.
  Copy it to path on the card.
- Trap: the program does not check the read. When the file is missing or from
  another compile, the strings are wrong and no error shows.
- The path is 1 to 127 characters.
- The literals together must be longer than the path. If not, the compile stops
  with #STRINGFILE PATH LONGER THAN THE STRINGS.
- Other errors: #STRINGFILE NEEDS #DATA, #STRINGFILE TWICE.

See [[Compiling]], [[ERRORS ON and OFF]].

## ERRORS ON and OFF

ERRORS OFF leaves out the run-time index checks on arrays in the code after it.
ERRORS ON puts them back. ON is the default.

```
DIM B(10) AS UBYTE, I AS UBYTE
ERRORS OFF
B(I) = 1
ERRORS ON
```

- The switch follows the source, not the run: it applies to the lines below it
  in the file.
- With the checks off, an index out of range reads or writes the memory past
  the array.
- Code under ERRORS OFF is smaller and faster.
- A constant index is checked at compile time in both modes.

See [[Arrays]].

## Errors

The first error stops the compile. pysyb prints the message, the line number and
the line of the source:

```
?MISSING AS: B IN 1
DIM B
```

The lists below have every message, in the order of the alphabet, signs first.
A message with WITHOUT in it is under Blocks. An error of the running program is
under Run-time errors.

- name stands for a name of the source, and n for a number.
- The line is the one the compiler was reading. For a block that is never
  closed it is the line that opens the block.
- LABEL NOT FOUND of a GOTO and JUMP INTO A BRANCH LEFT OUT come after the last
  line, and give line 0.
- (NAME.SYI n) after a message is line n of an included file. See
  [[Including files]].

These messages name a fault in the compiler, not in the source: BRANCH TOO FAR,
DATA RECORD LINKED LATE, REGION CUT LOST BYTES, REGION DATA NAMED OUTSIDE,
REGION SIZE CHANGED, ROMBANKS CUT LOST BYTES, RUNTIME IN RAM LOST BYTES, STRINGS
ADDED LATE, SUBS OVERLAP, T_FAR DOES NOT END AT $FFA0.

FILE NOT FOUND: SYB.TPL.BIN, SYB.TPL.BIN DOES NOT MATCH SYSBAS and SYB.TPL.BIN IS
NOT A TEMPLATE TABLE name the table of the run-time code in tpl/UXDOS. Make it
again with tpl/MKTPL.PY.

### Run-time errors

An error in the running program prints the message and an address, and ends the
program with exit code 255:

```
?BAD SUBSCRIPT ERROR AT $0821
```

The address is the place in the program that found the error. In a region the RAM
bank stands before it, as in $07:A06E.

- BAD SUBSCRIPT: an array index is not below the size of the array. ERRORS OFF
  leaves this test out. See [[Arrays]] and [[ERRORS ON and OFF]].
- DIVISION BY ZERO: the right side of / or MOD is 0.
- FILE NOT OPEN: PRINT #, INPUT #, LINPUT #, READ or WRITE has a handle that is
  not open. Test the result of OPEN for NOFILE. See [[Files]].
- LOAD ERROR: the program could not read its regions from its file. See
  [[Code in RAM banks]].
- OUT OF MEMORY: no RAM bank is free for a region.

### Blocks

These name a block that is not closed. The line is the one that opens it:

- ASM WITHOUT END ASM, DO WITHOUT LOOP, ENUM WITHOUT END ENUM, FOR WITHOUT NEXT,
  FUNCTION WITHOUT ENDFUNCTION, IF WITHOUT ENDIF, NAMESPACE WITHOUT END
  NAMESPACE, ON CASE WITHOUT END CASE, REPEAT WITHOUT END REPEAT, SELECT WITHOUT
  END SELECT, SUB WITHOUT ENDSUB, TYPE WITHOUT END TYPE, #KEEP WITHOUT #ENDKEEP.

These name an end with no block open. The same message comes when another block
inside is still open: DO, IF, then LOOP gives LOOP WITHOUT DO, as the IF has no
ENDIF.

- CASE WITHOUT ON CASE, ELSE WITHOUT IF, ELSEIF WITHOUT IF, END ASM WITHOUT ASM,
  END CASE WITHOUT ON CASE, END ENUM WITHOUT ENUM, END NAMESPACE WITHOUT
  NAMESPACE, END REPEAT WITHOUT REPEAT, END SELECT WITHOUT SELECT, END TYPE
  WITHOUT TYPE, ENDFUNCTION WITHOUT FUNCTION, ENDIF WITHOUT IF, ENDSUB WITHOUT
  SUB, LOOP WITHOUT DO, NEXT WITHOUT FOR, #ENDKEEP WITHOUT #KEEP.

These name a statement outside the block it needs:

- CONTINUE WITHOUT A LOOP: CONTINUE is not in a DO, FOR or REPEAT.
- EXIT name WITHOUT name: EXIT DO is not in a DO, EXIT FOR not in a FOR, or EXIT
  REPEAT not in a REPEAT.

### Messages, signs to B

- #DATA OVERLAPS THE CODE: the variables or the arrays, from the #DATA address
  on, meet the code.
- #DATA TWICE, #ORG TWICE, #ROMBANKS TWICE, #STRINGFILE TWICE: the line stands
  once in a program.
- #INCLUDE IN AN INCLUDED FILE: include both files in the program.
- #KEEP INSIDE #KEEP: an #ENDKEEP is missing before it.
- #ORG PAST THE ROM BANK: with #ROMBANKS, #ORG is below $FF75.
- #REGION_SLOT IS 0 TO 63: the slot is higher.
- #REGION_SLOT NEEDS 6502DOS: the compile is not for 6502DOS.
- #REGION_SLOT WITH #ORG, #DATA OR #ROMBANKS: a program for ROM has no regions.
- #ROMBANKS NEEDS #ORG AND #DATA: add both.
- #ROMBANKS SUB NOT FOUND: the name after the banks is no SUB, or a SUB that
  nothing calls.
- #STRINGFILE NEEDS #DATA: add #DATA.
- #STRINGFILE PATH LONGER THAN THE STRINGS: the program has too little text for
  a file of its own.
- % IS NOT A MARK: USE AS UWORD: a % right after a name.
- A CALL IN A POINTER: put the result of the call in a variable first.
- A CONST IS A NUMBER OR A STRING: a CONST cannot be a record.
- A FIELD HAS NO MARK: name: in a TYPE write NAME AS STRING * n, not NAME$.
- A FIELD IS NO FOR COUNTER: name: count with a variable.
- A FOR COUNTER IS A BYTE OR A WORD: a LONG does not count a FOR.
- A MARK AND AS: DIM A$ * 5 or DIM A AS STRING * 5, not both.
- A RECORD IS NOT A VALUE: name a field, as in R(1).X.
- A SUB CANNOT CALL ITSELF: use a loop.
- A TYPE IS NOT A VALUE: name: LEN(name) is the only use of a TYPE in an
  expression.
- ADDRESS NOT A CONSTANT: DIM ... AT takes a constant.
- ARRAY SIZE 0: the size is 1 or more.
- ARRAY SIZE NOT A CONSTANT: the size is a number or a CONST.
- ARRAYS TOO BIG: the arrays and strings together do not fit in low RAM.
- ASM CALLS A SUB WITHOUT PARAMETERS: JSR or JMP names a FUNCTION, or a SUB with
  parameters.
- ASM TAKES A CONSTANT OR @NAME: a variable with no @ in an ASM item. See
  [[ASM]].
- BAD #INCLUDE: the name is not in quotes, or is empty.
- BAD DEFAULT: name: the default of the parameter is not a constant, or not one
  string literal for a STRING.
- BAD ESCAPE: no such escape after a \. See [[Escaped strings]].
- BAD NAME: no letter after a dot.
- BAD STRING SIZE: the size is a number, 1 to 255.
- BAD SUBSCRIPT: a constant index is not below the size of the array. DIM B(5)
  has B(0) to B(4).
- BAD TAG: no such tag in { }, or no }. {{ is the character {. See [[Tags]].
- BIND NEEDS THE SAME MARK: one name has a $ and the other has none.
- BIND OF A FIELD, BIND OF A LABEL: BIND takes neither.
- BLOCK STATEMENT AFTER THEN: a block does not start after THEN. Put it on lines
  of its own, up to ENDIF.
- BRANCH OUT OF RANGE: the label is over 127 bytes away. Use JMP.
- BRANCH TAKES A LABEL: a number or @name after a branch in ASM.

### Messages, C to F

- CALLS NESTED TOO DEEP: more than 8 calls inside each other's arguments.
- CASE AFTER CASE ELSE: CASE ELSE is the last.
- CASE NEEDS A CONSTANT: ON CASE takes constants. SELECT CASE takes any value.
- CASE VALUE OVER 255: ON CASE tests a UBYTE.
- CASE VALUE TWICE: one ON CASE has the value in two CASEs.
- CONST PARAMETER: name: a parameter AS CONST is not assigned.
- DECLARE IN A SUB: move the DECLARE out of the SUB.
- DIVISION BY ZERO: / or MOD by a constant 0.
- DUPLICATE LABEL name: the ASM block has the label twice, or it names a SUB.
- DUPLICATE NAME name: the name is declared already in this SUB, this namespace
  or the program.
- ELSE AFTER ELSE, ELSEIF AFTER ELSE: ELSE is the last part of an IF.
- END NAMESPACE IN A SUB: an END SUB is missing before it.
- ENDFUNCTION IN A SUB, ENDSUB IN A FUNCTION: the end does not fit the start.
- ESCAPE OUT OF RANGE: an escape is over 255.
- EXIT CODE OUT OF RANGE: the code after END is 0 to 255.
- EXPRESSION TOO COMPLEX: put a part of the expression in a variable. See
  [[Operators]].
- FILE NOT FOUND: name: the file of an #INCLUDE, or the source, is missing or
  empty.

### Messages, G to M

- GOTO ACROSS ROM BANKS, GOTO ACROSS THE REGION, JUMP ACROSS ROM BANKS, JUMP
  ACROSS THE REGION: only a SUB call goes from one bank to another.
- JUMP INTO A BRANCH LEFT OUT: a GOTO names a label in a part of an IF that a
  constant condition never runs. See [[IF]].
- LABEL NOT FOUND: a GOTO names a label that its SUB, or the main program, does
  not have. In ASM the name follows, and the label is in the same ASM block.
- LINE TOO LONG: a line, with the lines joined to it by _, is over 254
  characters.
- LOCAL TO A SUB: name: SHOW.N names the local N from outside SHOW.
- LOCALS TOO BIG: the variables of one SUB are over 16384 bytes.
- MISSING (: CALL name needs brackets, also with no arguments.
- MISSING ( AFTER name: a function or an array needs its bracket.
- MISSING ): a bracket is not closed.
- MISSING AS: name: a number needs a type, as in DIM B AS UBYTE.
- MISSING QUOTE: a string has no closing quote on its line.
- MISSING WITH: a call through a pointer is CALL P WITH (1).
- MODE MUST BE O.READ, O.WRITE OR O.APPEND: the mode of OPEN is one of these
  names, not a variable or a number.

### Messages, N to R

- NAME TOO LONG: a name has at most 16 characters. Each part of a name with dots
  is counted alone.
- NAMESPACE IN A BLOCK, NAMESPACE IN A SUB: a NAMESPACE stands outside both.
- NESTED TOO DEEP: more than 16 blocks inside each other.
- NEXT name IS NOT THE FOR VARIABLE: the innermost FOR counts with another
  variable.
- NO DEFAULT: name: after a parameter with a default each one needs a default.
- NO ELSE IN A ONE-LINE IF: use IF, ELSE and ENDIF on lines of their own.
- NO LINE AFTER _: the last line of the file ends with _.
- NO POINTER TYPE FOR @name: @ of a SUB is only for a pointer. See
  [[Pointers to SUBs]].
- NO RETURN VALUE IN name: the FUNCTION has no RETURN with a value.
- NO SIZE FOR name: a string needs a size, as in DIM A$ * 20.
- NO SUCH ADDRESS MODE: the instruction does not take this operand.
- NOT A BYTE: an operand after #, or in zero page, is over 255 or an address.
- NOT A FIELD TYPE: name: the type of a field is a number type or STRING * n.
- NOT A FIELD: name: the TYPE has no such field.
- NOT A LABEL: name: a GOTO names something else.
- NOT A MEMBER OF name: the value is not in the ENUM of the parameter.
- NOT A NAMESPACE: name: the name before a dot is no namespace, SUB, ENUM or
  record.
- NOT A POINTER: name: CALL name, and name is a variable that is no pointer.
- NOT A SIMPLE NAME: name: a declaration takes no dot in the name.
- NOT A SUB: name: CALL or #KEEP names something else.
- NOT A VARIABLE: name: an assignment, a FOR or INPUT to a CONST, a SUB or an
  array with no index.
- NOT ALLOWED IN A NAMESPACE: only declarations and SUBs stand in a NAMESPACE.
- NOT AN ENUM: name: AS ENUM.name needs an ENUM above it.
- NOT YET: A START VALUE: assign the value on a line of its own.
- NOT YET: AN ARRAY OR A STRING AT AN ADDRESS: DIM ... AT takes one number.
- NOT YET: STRING ARRAYS: use an array of records with a STRING field.
- NUMBER TOO BIG: a LONG constant where 16 bits are the most.
- ON CASE NEEDS A BYTE: use SELECT CASE for wider values.
- OUT OF RAM BANKS: the source needs more memory than the compiler has. See
  [[Compiling]].
- OVERFLOW: a number is over 4294967295.
- POS NEEDS 0 OR 1, POS NEEDS 0 TO 3: the number after POS( is a number, not a
  variable. Only POS(0) and POS(1) can be assigned. See [[POS]].
- PROGRAM TOO BIG: the program and its variables pass $9EFF, or the code passes
  $FFFF. See [[Code in RAM banks]].
- PROGRAM TOO BIG FOR TWO ROM BANKS, PROGRAM TOO BIG FOR THREE ROM BANKS, ROM
  BANK FULL: the code does not fit the banks of #ROMBANKS.
- RAM BANK WRITE IN A REGION: a SUB in a region writes address 0, which selects
  the RAM bank it runs in.
- REGION n FULL: the region is over 8192 bytes. Move a SUB to another slot.
- REGION_BYTES NEEDS 0 TO 63: the slot is a number, not a CONST.
- RESERVED NAME name: the name is a word of the language.
- RETURN NEEDS A VALUE: a RETURN in a FUNCTION gives a value.
- RETURN OUTSIDE SUB: use END to end the program.

### Messages, S to Z

- SELECT CASE NEEDS A STRING VARIABLE: put a joined string in a variable first.
- STATEMENT BEFORE CASE: ON CASE and SELECT CASE have a CASE next.
- STEP 0, STEP MUST BE A CONSTANT, STEP TOO BIG: the step is a constant, not 0,
  that fits the counter.
- STRINGAT CANNOT BE ASSIGNED: StringAt only reads.
- SUB INSIDE A BLOCK, SUB INSIDE SUB: an end is missing before the SUB.
- SUB name HAS NO VALUE: a SUB is used in an expression, or has a RETURN with a
  value. Use a FUNCTION.
- SUB WITH A TYPE: USE FUNCTION: a SUB has AS after its brackets.
- SUBS CALL EACH OTHER: a SUB comes back to itself through other SUBs.
- SYNTAX ERROR: the line does not follow the rules. A statement with a wrong
  name, two statements on one line with a :, and a SUB called without brackets
  give it too.
- TO VALUE OUT OF RANGE, TO VALUE TOO BIG: the limit of a FOR does not fit the
  counter.
- TOO BIG FOR A BYTE: name, TOO BIG FOR A WORD: name, TOO BIG FOR A LONG: name:
  the value of a CONST or an ENUM member does not fit its type.
- TOO BIG FOR A PARAMETER: name: a parameter has the type of an ENUM with a
  member over 255.
- TOO BIG FOR A STRING: name: a string CONST is over 255 characters.
- TOO MANY ASM LABELS: one ASM block has at most 32 labels, and 32 jumps to
  labels further down.
- TOO MANY BINDS TO WORDS: a program has at most 64 BINDs to words of the
  language.
- TOO MANY BRANCHES TO LEAVE OUT, TOO MANY SUBS TO LEAVE OUT: more than 8192.
- TOO MANY CONST STRINGS: the string CONSTs are over 2048 bytes together.
- TOO MANY DEFAULTS: a program has at most 255 default values.
- TOO MANY NAMES: a program has at most 4080 names. See [[Compiling]].
- TOO MANY STRINGS: the string literals, with 2 bytes more for each, are over
  8192 bytes, or there are more than 4096.
- TOO MANY TYPES: a program has at most 240 TYPEs.
- TOO SMALL: name: the value of a CONST is under the range of its type.
- TYPE IN A SUB: move the TYPE out of the SUB.
- TYPE MISMATCH: a string where a number belongs, or a number where a string
  does.
- TYPE OVER 255 BYTES: the fields of one record are over 255 bytes.
- TYPE WITH NO FIELDS: a TYPE has at least one.
- UNDECLARED NAME name: the name has no DIM, CONST, SUB or FUNCTION, or is
  spelled another way there.
- USE AS ENUM.name: write AS ENUM.name, not AS name.
- VALUE NOT A CONSTANT: the value of a CONST or an ENUM member is worked out by
  the compiler.
- name DOES NOT MATCH name: the SUB differs from the DECLARE of the pointer.
- WRONG NUMBER OF ARGUMENTS: the call has more or fewer arguments than the SUB
  has parameters.
- ZERO PAGE FULL: the DIM ... AT ZP variables take over 48 bytes, or no free run
  is long enough.

See [[Compiling]].
