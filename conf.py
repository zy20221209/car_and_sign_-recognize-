base_url="https://api.moonshot.cn/v1"
api_key="sk-hGzOxTsDKmmDWrxcIQID6XnDy1eZ3E3TeKuwtqOiwFopTxXe"
model="moonshot-v1-8k"

# utils.py 或 conf.py 中
import sys
import os

def resource_path(relative_path):
    """ 获取资源的绝对路径，用于 PyInstaller 打包 """
    try:
        # PyInstaller 会把资源放在临时文件夹 _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)