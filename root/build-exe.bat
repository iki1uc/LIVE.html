@echo off
setlocal

set "SOURCE=%~dp0alt-archiv.html"
set "BUILD_DIR=%TEMP%\ALT_Archiv_Build_%RANDOM%%RANDOM%"
set "SED_FILE=%BUILD_DIR%\ALT-Archiv.sed"
set "OUTPUT=%~dp0ALT-Archiv.exe"
set "IEXPRESS=%SystemRoot%\System32\iexpress.exe"

if not exist "%SOURCE%" (
    echo ERROR: alt-archiv.html was not found next to this BAT file.
    exit /b 1
)

if not exist "%IEXPRESS%" set "IEXPRESS=%SystemRoot%\SysWOW64\iexpress.exe"
if not exist "%IEXPRESS%" (
    echo ERROR: IExpress is not available. Run this script on Windows.
    exit /b 1
)

mkdir "%BUILD_DIR%" || exit /b 1
copy /y "%SOURCE%" "%BUILD_DIR%\alt-archiv.html" >nul || goto :fail

> "%BUILD_DIR%\launch.bat" (
    echo @echo off
    echo set "DEST=%%LOCALAPPDATA%%\ALT-Archiv"
    echo if not exist "%%DEST%%" mkdir "%%DEST%%"
    echo copy /y "%%~dp0alt-archiv.html" "%%DEST%%\alt-archiv.html" ^>nul
    echo start "" "%%DEST%%\alt-archiv.html"
)

> "%SED_FILE%" echo [Version]
>>"%SED_FILE%" echo Class=IEXPRESS
>>"%SED_FILE%" echo SEDVersion=3
>>"%SED_FILE%" echo [Options]
>>"%SED_FILE%" echo PackagePurpose=InstallApp
>>"%SED_FILE%" echo ShowInstallProgramWindow=0
>>"%SED_FILE%" echo HideExtractAnimation=1
>>"%SED_FILE%" echo UseLongFileName=1
>>"%SED_FILE%" echo InsideCompressed=1
>>"%SED_FILE%" echo CAB_FixedSize=0
>>"%SED_FILE%" echo CAB_Resv=0
>>"%SED_FILE%" echo RebootMode=N
>>"%SED_FILE%" echo InstallPrompt=
>>"%SED_FILE%" echo DisplayLicense=
>>"%SED_FILE%" echo FinishMessage=
>>"%SED_FILE%" echo TargetName=%BUILD_DIR%\ALT-Archiv.exe
>>"%SED_FILE%" echo FriendlyName=ALT Archiv
>>"%SED_FILE%" echo AppLaunched=launch.bat
>>"%SED_FILE%" echo PostInstallCmd=^<None^>
>>"%SED_FILE%" echo AdminQuietInstCmd=
>>"%SED_FILE%" echo UserQuietInstCmd=
>>"%SED_FILE%" echo SourceFiles=SourceFiles
>>"%SED_FILE%" echo [SourceFiles]
>>"%SED_FILE%" echo SourceFiles0=%BUILD_DIR%\
>>"%SED_FILE%" echo [SourceFiles0]
>>"%SED_FILE%" echo %%FILE0%%=
>>"%SED_FILE%" echo %%FILE1%%=
>>"%SED_FILE%" echo [Strings]
>>"%SED_FILE%" echo FILE0="alt-archiv.html"
>>"%SED_FILE%" echo FILE1="launch.bat"

"%IEXPRESS%" /N /Q "%SED_FILE%"
if errorlevel 1 goto :fail
if not exist "%BUILD_DIR%\ALT-Archiv.exe" goto :fail

copy /y "%BUILD_DIR%\ALT-Archiv.exe" "%OUTPUT%" >nul || goto :fail
rmdir /s /q "%BUILD_DIR%"
echo Created: "%OUTPUT%"
exit /b 0

:fail
echo ERROR: Failed to build ALT-Archiv.exe.
echo Build files were left in: "%BUILD_DIR%"
exit /b 1
