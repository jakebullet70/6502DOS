10 REM STARTS CHOMP JR. GAMEKIT SHOWS THE TITLE, AND STARTS THIS PROGRAM AGAIN
20 REM WITH PLAY IN THE COMMAND LINE, AT $0780: A LENGTH BYTE AND THE TEXT.
30 T$=""
31 FOR I=1 TO PEEK($0780) 
32   T$=T$+CHR$(PEEK($0780+I))
33 NEXT
40 IF INSTR(T$," PLAY") THEN 60
45 REM ----------------------------------------------
50 CHAIN "C:\games\GAMEKIT.COM","C:\games\chompjr\CHOMPJR"
55 REM ----------------------------------------------
60 PRINT "CHOMP JR loads ..."
70 LOAD "C:\games\chompjr\CHOMPJR-GAME.BAS"
