cd /d %~dp0

pause

rmdir /s /q "build"
rmdir /s /q "dist"
del "clock_app.spec"

pause