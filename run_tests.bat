@echo off
setlocal
pushd "%~dp0" || exit /b 1

if not exist ".venv\Scripts\python.exe" (
    echo Run setup.bat first to create the virtual environment and install dependencies.
    popd
    exit /b 1
)

".venv\Scripts\python.exe" -m pytest -v --html=reports/test_report.html --self-contained-html
set "test_exit=%errorlevel%"

if "%test_exit%"=="0" goto open_report
if "%test_exit%"=="1" goto open_report
echo Pytest exited with code %test_exit%. See the terminal output for details.
goto done

:open_report
if exist "reports\test_report.html" (
    start "" "%CD%\reports\test_report.html"
) else (
    echo Report was not generated. See the terminal output for details.
)

:done
popd
exit /b %test_exit%
