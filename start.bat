@echo off
chcp 65001 >nul
echo ========================================================
echo   南投國中資訊研習 - 林鼎淵老師「串接工具、建立知識庫」工作台
echo ========================================================
echo.
echo 正在啟動本機網頁伺服器...
echo 網址：http://localhost:8080
echo.
start http://localhost:8080
python -m http.server 8080
pause
