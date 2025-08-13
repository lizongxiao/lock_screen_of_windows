import ctypes
import sys
import os
from ctypes import wintypes

def lock_screen():
    """
    使用Windows API锁定屏幕
    """
    try:
        # 加载user32.dll
        user32 = ctypes.windll.user32
        
        # 调用LockWorkStation函数来锁定屏幕
        result = user32.LockWorkStation()
        
        if result == 0:
            # 如果LockWorkStation失败，尝试使用SendMessage方法
            print("使用备用方法锁定屏幕...")
            # 发送WM_SYSCOMMAND消息来锁定屏幕
            SC_SCREENSAVE = 0xF140
            user32.SendMessageW(0xFFFF, 0x0112, SC_SCREENSAVE, 0)
            print("屏幕已锁定")
        else:
            print("屏幕已锁定")
            
    except Exception as e:
        print(f"锁定屏幕时出错: {e}")
        return False
    
    return True

def main():
    """
    主函数
    """
    print("正在锁定屏幕...")
    
    # 检查是否在Windows系统上运行
    if sys.platform != "win32":
        print("此程序只能在Windows系统上运行")
        input("按回车键退出...")
        return
    
    # 锁定屏幕
    if lock_screen():
        print("锁屏操作完成")
    else:
        print("锁屏操作失败")
    
    # 等待用户按键后退出（可选，因为锁屏后程序会继续运行）
    # input("按回车键退出...")

if __name__ == "__main__":
    main() 