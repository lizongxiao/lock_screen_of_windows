@echo off
echo 正在安装依赖...
pip install -r requirements.txt

echo.
echo 正在打包exe文件...
pyinstaller --onefile --windowed --name LockScreen lock_screen.py

echo.
echo 打包完成！exe文件位于 dist 文件夹中
echo 文件名为: LockScreen.exe
pause 