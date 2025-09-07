# main.py

from PyQt5.QtWidgets import QApplication
import sys
from window import Window

if __name__ == '__main__':
    # 创建QApplication对象，它是Qt程序的主要入口点，处理初始化和主要设置
    app = QApplication(sys.argv)
    
    # 实例化Window类，这是主窗口类
    window = Window()
    
    # 显示主窗口
    window.show()
    
    # 进入应用程序的主循环，等待事件的发生（如用户交互），直到退出被调用
    sys.exit(app.exec_())


