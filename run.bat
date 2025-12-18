@echo off
TITLE Social Media Trend Analyzer Server
CLS
ECHO ========================================================
ECHO      Starting Social Media Trend Analyzer...
ECHO ========================================================
ECHO.
ECHO [INFO] Checking for existing instances (Ports 3000, 4040)...
FOR %%P IN (3000 4040) DO (
  FOR /F "tokens=5" %%a IN ('netstat -aon ^| find ":%%P" ^| find "LISTENING"') DO (
    ECHO [INFO] Killing process %%a on port %%P...
    TASKKILL /F /PID %%a >NUL 2>&1
  )
)

ECHO [INFO] Launching server on port 3000...
ECHO [INFO] Browser will open automatically...
ECHO [INFO] Spark UI accessible at http://localhost:4040 (after running analysis)
ECHO.
ECHO [HINT] Press Ctrl+C to stop the server
ECHO.

node server.js

ECHO.
ECHO ========================================================
ECHO      Server has stopped.
ECHO ========================================================
PAUSE