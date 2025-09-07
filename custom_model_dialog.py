from PyQt5.QtWidgets import (
     QLabel, QPushButton, QDialog,
     QMessageBox,QLineEdit,QFormLayout
)

from PyQt5.QtCore import Qt

class CustomModelDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("配置自定义模型")
        self.setWindowModality(Qt.WindowModal)

        self.base_url = ""
        self.api_key = ""
        self.model_name = ""

        layout = QFormLayout()

        self.url_input = QLineEdit()
        self.key_input = QLineEdit()
        self.model_input = QLineEdit()

        layout.addRow(QLabel("Base URL:"), self.url_input)
        layout.addRow(QLabel("API Key:"), self.key_input)
        layout.addRow(QLabel("Model Name:"), self.model_input)

        confirm_btn = QPushButton("确认")
        confirm_btn.clicked.connect(self.accept)
        layout.addRow(confirm_btn)

        self.setLayout(layout)

    def accept(self):
        # 获取输入值
        self.base_url = self.url_input.text().strip()
        self.api_key = self.key_input.text().strip()
        self.model_name = self.model_input.text().strip()

        # 简单校验
        if not self.base_url or not self.api_key or not self.model_name:
            QMessageBox.warning(self, "输入错误", "请填写所有字段！")
            return

        super().accept()