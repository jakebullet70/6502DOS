@echo off
rem Starts x16emu in a window on build\6502DOS.ROM with the card build\6502DOS.IMG as C:, at scale 2, with the
rem emulator command keys off so Ctrl and Alt keys reach the X16. "build.py --card" writes the card, and
rem files saved on it stay in it until the next --card overwrites them. Arguments pass to x16emu.
if "%EMU%"=="" set EMU=C:\8bitProgramming\x16emu\x16emu.exe
start "" "%EMU%" -rom "%~dp0build\6502DOS.ROM" -sdcard "%~dp0build\6502DOS.IMG" -scale 2 -noemucmdkeys %*
