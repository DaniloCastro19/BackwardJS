@echo off
REM BackwardJS Project - Build Automation Wrapper for Windows
REM Usage: make.bat <target> [FILE=<file.back>]

setlocal enabledelayedexpansion

if "%1"=="" goto help
if "%1"=="help" goto help
if "%1"=="build" goto build
if "%1"=="interpret" goto interpret
if "%1"=="transpile" goto transpile
if "%1"=="wasm" goto wasm
if "%1"=="serve" goto serve
if "%1"=="clean" goto clean
if "%1"=="test" goto test

echo Error: Unknown target "%1"
echo Run 'make.bat help' for usage information
exit /b 1

:help
echo.
echo BackwardJS Project - Build Automation
echo ======================================
echo.
echo Usage: make.bat [target] [options]
echo.
echo Available targets:
echo   help              - Show this help message
echo   build             - Build (transpile all .back files to C)
echo   interpret         - Interpret a .back file (requires FILE=file.back)
echo   transpile         - Transpile .back to C (requires FILE=file.back)
echo   wasm              - Compile .c to .wasm (requires FILE=file.c and emcc)
echo   serve             - Start local web server (port 8000)
echo   clean             - Remove generated .c files
echo   test              - Run interpreter tests
echo.
echo Examples:
echo   make.bat interpret FILE=test/operaciones.back
echo   make.bat transpile FILE=test/operaciones.back
echo   make.bat wasm FILE=test/operaciones.c
echo   make.bat serve
echo   make.bat build
echo   make.bat test
echo   make.bat clean
echo.
exit /b 0

:build
echo Building BackwardJS project...
cd src\c_transpiler
for %%f in (..\..\test\*.back) do (
    echo Transpiling %%f...
    python main.py %%f
)
cd ..\..
echo Build complete!
exit /b 0

:interpret
if "%2"=="" (
    echo Error: FILE argument required
    echo Usage: make.bat interpret FILE=file.back
    exit /b 1
)
for /f "tokens=2 delims==" %%a in ("%2=%3") do (
    set FILE=%%~a
)
for %%i in ("!FILE!") do set "ABS_PATH=%%~fi"
echo Interpreting !FILE!...
cd src\interpreter
python main.py "!ABS_PATH!"
cd ..\..
exit /b %ERRORLEVEL%

:transpile
if "%2"=="" (
    echo Error: FILE argument required
    echo Usage: make.bat transpile FILE=file.back
    exit /b 1
)
for /f "tokens=2 delims==" %%a in ("%2=%3") do (
    set FILE=%%~a
)
for %%i in ("!FILE!") do set "ABS_PATH=%%~fi"
echo Transpiling !FILE!...
cd src\c_transpiler
python main.py "!ABS_PATH!"
cd ..\..
exit /b %ERRORLEVEL%

:wasm
if "%2"=="" (
    echo Error: FILE argument required
    echo Usage: make.bat wasm FILE=file.c
    exit /b 1
)
for /f "tokens=2 delims==" %%a in ("%2=%3") do (
    set FILE=%%~a
)
for %%i in ("!FILE!") do set "ABS_PATH=%%~fi"
where emcc >/dev/null 2>/dev/null
if %ERRORLEVEL% neq 0 (
    echo Error: emcc not found. Please activate Emscripten SDK.
    echo Visit: https://emscripten.org/docs/getting_started/downloads.html
    exit /b 1
)
echo Compiling !FILE! to WebAssembly...
set "OUTPUT=!ABS_PATH:.c=.wasm!"
emcc "!ABS_PATH!" -o "!OUTPUT!" -s STANDALONE_WASM -s EXPORTED_FUNCTIONS="[""_main""]" --no-entry
if %ERRORLEVEL% equ 0 (
    echo Successfully compiled to !OUTPUT!
) else (
    echo Error: Compilation failed
)
exit /b %ERRORLEVEL%

:serve
echo Starting web server at http://localhost:8000
echo Press Ctrl+C to stop
cd src
python -m http.server 8000
cd ..
exit /b %ERRORLEVEL%

:clean
echo Cleaning generated .c files...
for /r "test" %%f in (*.c) do (
    echo Removing %%f
    del "%%f"
)
echo Clean complete!
exit /b 0

:test
echo Running interpreter tests...
call :clean
cd src\interpreter
echo Running print_test.back...
python main.py ../../test/print_test.back
echo Running operaciones.back...
python main.py ../../test/operaciones.back
cd ..\..
echo Tests complete!
exit /b 0
