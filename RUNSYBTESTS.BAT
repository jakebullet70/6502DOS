@echo off
rem Runs the SysBAS tests in SYSBAS\tests, headless, on build\6502DOS.ROM. BUILD first.
rem   RUNSYBTESTS           run them all
rem   RUNSYBTESTS SKEL ...  run only the tests named
rem   RUNSYBTESTS --target x16   run them on the stock X16 ROM, which needs no BUILD
if "%PYTHON%"=="" set PYTHON=C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe
"%PYTHON%" "%~dp0SYSBAS\tests.py" %*
pause
