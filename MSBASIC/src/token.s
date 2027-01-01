		init_token_tables

		keyword_rts "END", END, TOKEN_END
		keyword_rts "FOR", FOR
		keyword_rts "NEXT", NEXT, TOKEN_NEXT
		keyword_rts "DATA", DATA
.if .def(CONFIG_FILE) && !.def(CONFIG_INPUT_HASH)
		keyword_rts "INPUT#", INPUTH
.endif
		keyword_rts "INPUT", INPUT
		keyword_rts "DIM", DIM
		keyword_rts "READ", READ
.ifdef APPLE
		keyword_rts "PLT", PLT
.elseif !.def(CONFIG_NO_LET)
		keyword_rts "LET", LET
.endif
		keyword_rts "GOTO", GOTO, TOKEN_GOTO
		keyword_rts "RUN", RUN
		keyword_rts "IF", IF, TOKEN_IF
.ifdef CONFIG_LABELS
		keyword_rts "RESTORE", RESTORE_STMT
.else
		keyword_rts "RESTORE", RESTORE
.endif
		keyword_rts "GOSUB", GOSUB, TOKEN_GOSUB
		keyword_rts "RETURN", POP
.ifdef APPLE
		keyword_rts "TEX", TEX, TOKEN_REM
.else
		keyword_rts "REM", REM, TOKEN_REM
.endif
		keyword_rts "STOP", STOP
		keyword_rts "ON", ON, TOKEN_ON
.ifdef CONFIG_NULL
		keyword_rts "NULL", NULL
.endif
.ifdef KBD
		keyword_rts "PLOD", PLOD
		keyword_rts "PSAV", PSAV
		keyword_rts "VLOD", VLOD
		keyword_rts "VSAV", VSAV
.endif
.ifndef CONFIG_NO_POKE
		keyword_rts "WAIT", WAIT
.endif
.ifndef KBD
		keyword_rts "LOAD", LOAD
		keyword_rts "SAVE", SAVE
.endif
.ifdef CONFIG_CBM_ALL
		keyword_rts "VERIFY", VERIFY
.endif
		keyword_rts "DEF", DEF
.ifdef KBD
		keyword_rts "SLOD", SLOD
.endif
.ifndef CONFIG_NO_POKE
		keyword_rts "POKE", POKE
.endif
.ifdef CONFIG_DEEK
		keyword_rts "DOKE", DOKE
.endif
.if .def(CONFIG_FILE) && !.def(CONFIG_PRINT_HASH)
		keyword_rts "PRINT#", PRINTH
.endif
.ifdef CONFIG_PRINT_HASH
		keyword_rts "PRINT", PRINT_STMT, TOKEN_PRINT
.else
		keyword_rts "PRINT", PRINT, TOKEN_PRINT
.endif
.ifdef CONFIG_BLOCK
		keyword_rts "CONTINUE", CONTINUE ; before CONT, or it reads as CONT INUE
.endif
		keyword_rts "CONT", CONT
		keyword_rts "LIST", LIST
.ifdef CONFIG_CBM_ALL
		keyword_rts "CLR", CLEAR, TOKEN_CLEAR
.else
		keyword_rts "CLEAR", CLEAR, TOKEN_CLEAR
.endif
.ifdef CONFIG_FILE
		keyword_rts "CMD", CMD
		keyword_rts "SYS", SYS
		keyword_rts "OPEN", OPEN
		keyword_rts "CLOSE", CLOSE
.endif
.ifndef CONFIG_SMALL
		keyword_rts "GET", GET
.endif
.ifdef KBD
		keyword_rts "PRT", PRT
.endif
		keyword_rts "NEW", NEW
.ifdef CONFIG_BLOCK
		keyword_rts "ELSE", ELSE, TOKEN_ELSE
		keyword_rts "DO", DO, TOKEN_DO
		keyword_rts "LOOP", LOOP, TOKEN_LOOP
		keyword_rts "EXIT", BLK_EXIT, TOKEN_EXIT
.endif
.ifdef CONFIG_TEXTAT
		keyword_rts "TEXTAT", TEXTAT
.endif
.ifdef CONFIG_PAUSE
		keyword_rts "PAUSE", PAUSE
.endif
.ifdef CONFIG_VERA
		keyword_rts "VPOKE", VPOKE
		keyword_rts "SCREEN", SCREEN
		keyword_rts "PSET", PSET
		keyword_rts "LINE", LINE
		keyword_rts "FRAME", FRAME
		keyword_rts "RECT", RECT
		keyword_rts "CIRCLE", CIRCLE
		keyword_rts "CHAR", CHAR
		keyword_rts "VMEMSET", VMEMSET
		keyword_rts "MEMCPYMV", MEMCPYMV
		keyword_rts "MEMCPYVM", MEMCPYVM
		keyword_rts "VLOAD", VLOAD
		keyword_rts "SPRITE", SPRITE, TOKEN_SPRITE
.endif
.ifdef CONFIG_SCREEN
		keyword_rts "CLS", CLS
		keyword_rts "LOCATE", LOCATE
		keyword_rts "COLOR", COLOR, TOKEN_COLOR
.endif
.ifdef CONFIG_QUIT
		keyword_rts "QUIT", QUIT
.endif
.ifdef CONFIG_HELP
		keyword_rts "HELP", HELP
.endif
.ifdef DOS6502
		keyword_rts "KILL", KILL
		keyword_rts "NAME", NAME
		keyword_rts "FILES", FILES
.endif
.ifdef CONFIG_MOUSE
		keyword_rts "MOUSE", MOUSE, TOKEN_MOUSE ; a function too (eval.s)
.endif

		count_tokens

		keyword	"TAB(", TOKEN_TAB
		keyword	"TO", TOKEN_TO
		keyword	"FN", TOKEN_FN
.ifndef CONFIG_NO_SPC
		keyword	"SPC(", TOKEN_SPC
.endif
		keyword	"THEN", TOKEN_THEN
		keyword	"NOT", TOKEN_NOT
		keyword	"STEP", TOKEN_STEP
		keyword	"+", TOKEN_PLUS
		keyword	"-", TOKEN_MINUS
		keyword	"*"
		keyword	"/"
.ifdef KBD
		keyword	"#"
.else
		keyword	"^"
.endif
		keyword	"AND"
		keyword	"OR"
.ifdef CONFIG_MOD
		keyword	"MOD", TOKEN_MOD
.endif
		keyword	">", TOKEN_GREATER
		keyword	"=", TOKEN_EQUAL
		keyword	"<"
.ifdef CONFIG_VERA
; SPRITE's clause words, in the order of SPR_TABLE (vera.s). They crunch only in
; a SPRITE statement (program.s). Before TOKEN_SGN, so FRM_ELEMENT gives ?SYNTAX.
		keyword	"OFF", TOKEN_OFF
		keyword	"AT"
		keyword	"SHAPE"
		keyword	"LOWCOL"
		keyword	"HICOL"
		keyword	"XYSIZE"
		keyword	"XYFLIP"
		keyword	"ZDEPTH"
		keyword	"MASK"
		keyword	"HIT", TOKEN_HIT
.endif

        .segment "VECTORS"
UNFNC:

		keyword_addr "SGN", SGN, TOKEN_SGN
		keyword_addr "INT", INT
		keyword_addr "ABS", ABS
.ifdef KBD
		keyword_addr "VER", VER
.endif
.ifndef CONFIG_NO_POKE
  .ifdef CONFIG_RAM
		keyword_addr "USR", IQERR
  .else
		keyword_addr "USR", USR, TOKEN_USR
  .endif
.endif
		keyword_addr "FRE", FRE
		keyword_addr "POS", POS
		keyword_addr "SQR", SQR
		keyword_addr "RND", RND
		keyword_addr "LOG", LOG
		keyword_addr "EXP", EXP
.segment "VECTORS"
UNFNC_COS:
		keyword_addr "COS", COS
.segment "VECTORS"
UNFNC_SIN:
		keyword_addr "SIN", SIN
.segment "VECTORS"
UNFNC_TAN:
		keyword_addr "TAN", TAN
.segment "VECTORS"
UNFNC_ATN:
		keyword_addr "ATN", ATN
.ifdef KBD
		keyword_addr "GETC", GETC
.endif
.ifndef CONFIG_NO_POKE
		keyword_addr "PEEK", PEEK
.endif
.ifdef CONFIG_DEEK
		keyword_addr "DEEK", DEEK
.endif
		keyword_addr "LEN", LEN
		keyword_addr "STR$", STR
		keyword_addr "VAL", VAL
		keyword_addr "ASC", ASC
		keyword_addr "CHR$", CHRSTR
.ifdef CONFIG_HEXBIN
		keyword_addr "HEX$", HEXSTR
		keyword_addr "BIN$", BINSTR
.endif
.ifdef CONFIG_CASE
		keyword_addr "UCASE$", UCASESTR
		keyword_addr "LCASE$", LCASESTR
.endif
.ifdef CONFIG_VERA
		keyword_addr "SPRITEHIT", SPRITEHIT
.endif
.ifdef CONFIG_KEYHELD
		keyword_addr "KEYHELD", KEYHELD
.endif
.ifdef CONFIG_JOY
		keyword_addr "JOY", JOY
.endif
		keyword_addr "LEFT$", LEFTSTR, TOKEN_LEFTSTR
		keyword_addr "RIGHT$", RIGHTSTR
		keyword_addr "MID$", MIDSTR, TOKEN_MIDSTR
.ifdef CONFIG_INSTR
		keyword	"INSTR", TOKEN_INSTR
.endif
.ifdef CONFIG_RPT
		keyword	"RPT$", TOKEN_RPTSTR
.endif
.ifdef CONFIG_PI
		keyword	"PI", TOKEN_PI
.endif
.ifdef CONFIG_BITFN
		keyword	"XOR", TOKEN_XOR
		keyword	"SHL", TOKEN_SHL
		keyword	"SHR", TOKEN_SHR
.endif
.ifdef CONFIG_VERA
		keyword	"VPEEK", TOKEN_VPEEK
		keyword	"POINT", TOKEN_POINT
.endif
.if .def(CONFIG_2) && !.def(CONFIG_NO_GO)
		keyword	"GO", TOKEN_GO
.endif
.ifdef CONFIG_TOKEN2
; THE SECOND LIST: STATEMENTS AND COMMAND$, EACH TOKEN2 AND A BYTE THAT COUNTS FROM 1.
; AN ENTRY IS keyword_addr "NAME", ROUTINE. A NAME HAS 2 CHARACTERS OR MORE,
; AND THE SECOND BYTE STAYS BELOW " ", WHICH CHRGET SKIPS.
        .segment "DUMMY"
KW1_COUNT := <(*-DUMMY_START)
        .segment "VECTORS"
TOKEN2_ADDRESS_TABLE:
.ifdef CONFIG_SOUND
		keyword_addr "SOUND", SOUND
.endif
.ifdef CONFIG_PALETTE
		keyword_addr "PALETTE", SETPALETTE
.endif
.ifdef CONFIG_CHAIN
		keyword_addr "CHAIN", CHAIN
.endif
.ifdef CONFIG_COMMANDSTR
		keyword_addr "COMMAND$", SYNERR	; a function (UNARY in eval.s), no statement
        .segment "DUMMY"
TOKEN2_COMMANDSTR := <(*-DUMMY_START-KW1_COUNT)
.endif

        .segment "DUMMY"
KW2_COUNT := <(*-DUMMY_START-KW1_COUNT)
        .assert KW1_COUNT <= TOKEN2-$80, error, "the first keyword list runs into TOKEN2"
        .assert KW2_COUNT <= $1F, error, "the second keyword list is full"
.endif
        .segment "KEYWORDS"
		.byte   0

        .segment "VECTORS"
; MATHTBL HAS ONE ENTRY PER BINARY OPERATOR TOKEN (TOKEN_PLUS UP TO
; TOKEN_GREATER), THEN UNARY MINUS, NOT AND THE RELATIONAL OPERATORS.
MT_NEGOP = (TOKEN_GREATER-TOKEN_PLUS)*3
MT_EQUOP = MT_NEGOP+3
MT_RELOPS = MT_NEGOP+6
MATHTBL:
        .byte   $79
        .word   FADDT-1
        .byte   $79
        .word   FSUBT-1
        .byte   $7B
        .word   FMULTT-1
        .byte   $7B
        .word   FDIVT-1
        .byte   $7F
        .word   FPWRT-1
        .byte   $50
        .word   TAND-1
        .byte   $46
        .word   OR-1
.ifdef CONFIG_MOD
        .byte   $7B
        .word   MODT-1
.endif
        .byte   $7D
        .word   NEGOP-1
        .byte   $5A
        .word   EQUOP-1
        .byte   $64
        .word   RELOPS-1
