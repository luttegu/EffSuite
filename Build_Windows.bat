@echo off
setlocal
if not exist "%~dp0.venv\Scripts\python.exe" (
  echo Run Setup_Windows.bat first.
  pause
  exit /b 2
)
pushd "%~dp0"
".venv\Scripts\python.exe" -m pip install pyinstaller markdown
if errorlevel 1 goto failed
rem Version = compilation date (2026.12.09; 2026.12.09.1, .2, ... for the next builds the same day) and build time.
".venv\Scripts\python.exe" tools\stamp_version.py
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean EffSuite.spec
if errorlevel 1 goto failed
for %%F in (README.md RELEASE_NOTES.md THIRD_PARTY_NOTICES.md) do copy /y "%%F" "dist\EffSuite\%%F" >nul
if errorlevel 1 goto failed
if not exist "dist\EffSuite\docs" mkdir "dist\EffSuite\docs"
copy /y "docs\*.md" "dist\EffSuite\docs\" >nul
if errorlevel 1 goto failed
rem Windows has no default program for .md files: the shortcuts open HTML pages.
".venv\Scripts\python.exe" tools\docs_to_html.py dist\EffSuite
if errorlevel 1 goto failed
copy /y "src\effsuite\assets\templates\Material_Composition.xlsx" "dist\EffSuite\Material_Composition.xlsx" >nul
echo GUI and CLI executables are in dist\EffSuite.
echo To create an installer, compile installer\EffSuite.iss with Inno Setup 7.
popd
pause
exit /b 0
:failed
popd
pause
exit /b 1
