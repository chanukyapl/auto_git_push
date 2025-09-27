@echo off
pip install pyinstaller
pyinstaller --onefile auto_git_push_crossplatform.py
echo Build complete. Executable is in dist\ folder.
pause