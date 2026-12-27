@echo off
rem Runs 6502DOS in x16emu, the Commander X16 emulator, with the SD card 6502DOS.IMG.
rem Files saved on the X16 stay in 6502DOS.IMG.
rem -noemucmdkeys gives the Ctrl keys to 6502DOS: without it x16emu keeps Ctrl+S, Ctrl+V and others.
rem Arguments pass on to x16emu, such as -scale 2 or -fullscreen; x16emu\x16emu.exe -help lists them.
cd /d "%~dp0"
x16emu\x16emu.exe -rom 6502DOS.ROM -sdcard 6502DOS.IMG -rtc -nohostfs -noemucmdkeys %*
