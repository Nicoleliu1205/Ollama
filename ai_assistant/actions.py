import os
import pyautogui
import subprocess
import platform

def open_file(path):
    """打开指定文件或程序"""
    if platform.system() == "Windows":
        os.startfile(path)
    elif platform.system() == "Darwin":
        subprocess.run(["open", path])
    else:
        subprocess.run(["xdg-open", path])

def click_at(x, y):
    """在屏幕上点击指定坐标"""
    pyautogui.click(x, y)

def type_text(text):
    """自动输入文字"""
    pyautogui.typewrite(text)

ACTION_MAP = {
    "open_file": open_file,
    "click": click_at,
    "type_text": type_text,
}
