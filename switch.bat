@echo off
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

set "SCRIPT_DIR=%~dp0"
set "DATASETS_DIR=%SCRIPT_DIR%datasets"
set "CONFIGS_DIR=%SCRIPT_DIR%configs"
set "ENV_FILE=%SCRIPT_DIR%.env"

:: Read current .env
set "CUR_DATASET="
set "CUR_CONFIG="
if exist "%ENV_FILE%" (
    for /f "tokens=1,2 delims==" %%a in ('type "%ENV_FILE%" ^| findstr /b "MG_"') do (
        if "%%a"=="MG_DATASET" set "CUR_DATASET=%%b"
        if "%%a"=="MG_CONFIG" set "CUR_CONFIG=%%b"
    )
)

:: No arguments - show status
if "%~1"=="" (
    echo.
    echo === Memgraph Dataset Manager ===
    echo.
    echo Active dataset : %CUR_DATASET%
    echo Active config  : %CUR_CONFIG%
    echo.
    echo Available datasets:
    for /d %%d in ("%DATASETS_DIR%\*") do (
        if /i not "%%~nxd"=="_template" (
            set "MARK="
            if "%%~nxd"=="%CUR_DATASET%" set "MARK= ^<- active"
            echo   %%~nxd!MARK!
        )
    )
    echo.
    echo Available configs:
    for %%f in ("%CONFIGS_DIR%\*.conf") do (
        set "CNAME=%%~nf"
        set "MARK="
        if "!CNAME!"=="%CUR_CONFIG%" set "MARK= ^<- active"
        echo   !CNAME!!MARK!
    )
    echo.
    echo Usage:
    echo   switch.bat ^<dataset^>
    echo   switch.bat ^<dataset^> --config optimized
    echo   switch.bat ^<dataset^> --create
    echo.
    docker compose -f "%SCRIPT_DIR%docker-compose.yml" ps 2>nul
    echo.
    exit /b 0
)

set "DATASET=%~1"
set "CONFIG="
set "CREATE=0"
shift

:parse_args
if "%~1"=="" goto done_args
if /i "%~1"=="--config" (
    set "CONFIG=%~2"
    shift & shift
    goto parse_args
)
if /i "%~1"=="--create" (
    set "CREATE=1"
    shift
    goto parse_args
)
echo Error: Unknown option '%~1'
exit /b 1
:done_args

:: Create if requested
if "%CREATE%"=="1" (
    if not exist "%DATASETS_DIR%\%DATASET%" (
        echo Creating dataset '%DATASET%'...
        xcopy /e /i /q "%DATASETS_DIR%\_template" "%DATASETS_DIR%\%DATASET%" >nul
        echo Created: %DATASETS_DIR%\%DATASET%
    ) else (
        echo Dataset '%DATASET%' already exists
    )
)

:: Check dataset exists
if not exist "%DATASETS_DIR%\%DATASET%" (
    echo Error: Dataset '%DATASET%' not found
    echo Use: switch.bat %DATASET% --create
    exit /b 1
)

:: Default config
if "%CONFIG%"=="" (
    if "%CUR_CONFIG%"=="" (
        set "CONFIG=default"
    ) else (
        set "CONFIG=%CUR_CONFIG%"
    )
)

:: Validate config
if not exist "%CONFIGS_DIR%\%CONFIG%.conf" (
    echo Error: Config '%CONFIG%' not found
    exit /b 1
)

echo.
echo Switching...
echo   Dataset : %CUR_DATASET% -^> %DATASET%
echo   Config  : %CUR_CONFIG% -^> %CONFIG%
echo.

:: Update .env
(
    echo # Active dataset and config
    echo # Managed by switch.bat - do not edit manually
    echo MG_DATASET=%DATASET%
    echo MG_CONFIG=%CONFIG%
) > "%ENV_FILE%"

:: Restart
docker compose -f "%SCRIPT_DIR%docker-compose.yml" down 2>nul
docker compose -f "%SCRIPT_DIR%docker-compose.yml" up -d

echo.
echo Done! Memgraph is running with:
echo   Dataset : %DATASET%
echo   Config  : %CONFIG%
echo   Bolt    : bolt://localhost:7687
echo   Lab     : http://localhost:3002
echo.

endlocal
