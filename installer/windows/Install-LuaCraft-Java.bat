@echo off
setlocal
cd /d "%~dp0\..\.."
where py >nul 2>nul
if errorlevel 1 (
  echo Python 3 was not found.
  echo Install Python 3.10 or newer from https://www.python.org/downloads/windows/
  echo Enable the Python Launcher during setup.
  pause
  exit /b 1
)
py -3 installer\windows\luacraft_java_installer.py
if errorlevel 1 (
  echo.
  echo LuaCraft Java installer exited with an error.
  pause
)
