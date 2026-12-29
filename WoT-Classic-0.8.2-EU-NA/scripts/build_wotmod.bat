@echo off
setlocal
set "PROJECT_ROOT=%~dp0.."
set "PYTHON27=C:\Python27\python.exe"

if not exist "%PYTHON27%" (
    echo ERROR: Python 2.7 was not found at %PYTHON27%
    echo Edit PYTHON27 in this .bat file to match your Python 2.7 install path.
    pause
    exit /b 1
)

"%PYTHON27%" -m py_compile "%PROJECT_ROOT%\src\mod_wot_classic_082.py"
if errorlevel 1 (
    echo ERROR: Python 2.7 compilation failed.
    pause
    exit /b 1
)

py -3 "%PROJECT_ROOT%\tools\package_wotmod.py"
if errorlevel 1 (
    echo ERROR: .wotmod packaging failed. Check that Python 3 is available through the py launcher.
    pause
    exit /b 1
)

echo Build finished.
pause
