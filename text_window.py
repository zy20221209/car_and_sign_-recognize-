# text_window.py

from PyQt5.QtWidgets import (
     QTextEdit, QMainWindow
)

class TxtWindow(QMainWindow):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.set_ui()
        self.loadFile("help.docx")

    def set_ui(self):
        # 创建QTextEdit控件用于显示文本内容
        self.text_edit=QTextEdit()
        self.text_edit.setReadOnly(True)
        self.setCentralWidget(self.text_edit)
        # 页面标题
        self.setWindowTitle('拓展文档')
        self.setGeometry(400, 400, 800, 600)
    def loadFile(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
                self.text_edit.setText(content)
        except Exception as e:
            self.text_edit.setText(f"无法打开文件：{str(e)}")
