@echo off
if "%~2"=="" (
    echo Usage: setup_service_win.bat "C:\path\to\executable.exe" "C:\path\to\repo"
    exit /b 1
)
set EXEC_PATH=%~1
set REPO_PATH=%~2
set TASK_NAME=AutoGitPush
schtasks /create /tn %TASK_NAME% /tr "%EXEC_PATH%" /sc onlogon /rl highest /f
echo Scheduled task created.