10 REM STARTS CHOMP JR. GAMEKIT SHOWS THE TITLE, AND STARTS THIS PROGRAM AGAIN
20 REM WITH PLAY BEHIND THE NAME OF THIS FILE IN THE COMMAND LINE.
40 IF COMMAND$="PLAY" THEN GOTO LOADGAME
45 REM ----------- main menmu -----------------------
50 CHAIN "C:\games\GAMEKIT.COM","C:\games\chompjr\CHOMPJR"
55 REM ----------------------------------------------
56 REM ----------------------------------------------
60 LOADGAME: PRINT "Loading CHOMP JR BASIC code ..."
70 LOAD "C:\games\chompjr\CHOMPJR-GAME.BAS"
