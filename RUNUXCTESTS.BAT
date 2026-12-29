@echo off
rem Runs the UXCBASIC tests in UXCBASIC\tests, headless, on build\6502DOS.ROM. BUILD first.
rem   RUNUXCTESTS           run them all
rem   RUNUXCTESTS SKEL ...  run only the tests named
rem   RUNUXCTESTS --target x16   run them on the stock X16 ROM, which needs no BUILD
if "%PYTHON%"=="" set PYTHON=C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe
"%PYTHON%" "%~dp0UXCBASIC\tests.py" %*
pause
