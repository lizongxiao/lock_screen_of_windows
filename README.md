# Windows 锁屏程序

这是一个简单的Windows锁屏程序，可以快速锁定您的计算机屏幕。

## 功能特点

- 一键锁定Windows屏幕
- 支持Windows 10/11系统
- 使用Windows API，安全可靠
- 打包成独立的exe文件，无需安装Python

## 使用方法

### 方法1：直接运行批处理文件（推荐）
1. 双击运行 `build.bat`
2. 等待打包完成
3. 在 `dist` 文件夹中找到 `LockScreen.exe`
4. 双击运行即可锁定屏幕

### 方法2：手动打包
1. 安装依赖：`pip install -r requirements.txt`
2. 打包程序：`pyinstaller --onefile --windowed --name LockScreen lock_screen.py`
3. 在 `dist` 文件夹中找到生成的exe文件

## 运行要求

- Windows 10/11 系统
- Python 3.7+ (仅用于打包，运行exe不需要)
- 管理员权限（某些情况下可能需要）

## 注意事项

- 此程序使用Windows API调用系统锁屏功能
- 运行后屏幕会立即锁定，需要输入密码解锁
- 程序运行后会自动退出，不会在后台运行

## 技术说明

程序使用Python的ctypes库调用Windows API：
- `user32.LockWorkStation()` - 主要锁屏方法
- `user32.SendMessageW()` - 备用锁屏方法

## 文件说明

- `lock_screen.py` - 主程序源代码
- `requirements.txt` - Python依赖包
- `build.bat` - 自动打包脚本
- `README.md` - 说明文档 