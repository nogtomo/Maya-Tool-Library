@echo off
cd /d %~dp0

:: 同梱したミニPythonを使って起動する
".\python-bin\python.exe" launcher.py

pause