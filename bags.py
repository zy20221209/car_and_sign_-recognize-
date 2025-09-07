# bags.py

# 导入 OpenCV（cv2），用于图像和视频处理
import cv2

# 导入 PyTorch 库，YOLO 模型依赖于它来进行深度学习推理
import torch

# 从 PyQt5.QtWidgets 导入常用控件，包括应用程序、窗口、标签、按钮等
from PyQt5.QtWidgets import (
    QListWidgetItem, QWidget, QLabel, QPushButton, QVBoxLayout,
    QFileDialog, QHBoxLayout, QListWidget, QDialog,
    QGroupBox, QMessageBox,QMainWindow,QAction,QInputDialog
)

# 从 PyQt5.QtGui 导入 QPixmap 和 QImage 类，用于显示图像
from PyQt5.QtGui import QPixmap, QImage

# 从 PyQt5.QtCore 导入 Qt（用于标志位）、QThread（多线程）和 pyqtSignal（信号机制）
from PyQt5.QtCore import Qt

# 从 ultralytics 导入 YOLO 类，用于加载和运行 YOLOv8 模型
from ultralytics import YOLO

# 自定义包
from detect_thread import DetectThread
from ai_panel import AIPanel
from conf_window import ConfWindow
# from text_window import TxtWindow
import sys
import subprocess

import conf

from custom_model_dialog import CustomModelDialog

# CLASS_NAMES = ['catsEye', 'craks', 'patchs', 'vehicles', 'roadAsphalt',
#                'roadMarking', 'roadPaved', 'roadUnpaved', 'speedBump',
#                'stormDrain', 'waterPuddle']

# CLASS_NAMES=['Green Light', 'Red Light', 'Speed Limit 10', 'Speed Limit 100',
#               'Speed Limit 110', 'Speed Limit 120', 'Speed Limit 20', 'Speed Limit 30', 
#               'Speed Limit 40', 'Speed Limit 50', 'Speed Limit 60', 'Speed Limit 70', 
#               'Speed Limit 80', 'Speed Limit 90', 'Stop']

# CLASS_NAMES=["car", "bus", "truck", "person", "bicycle", "motorcycle", "traffic sign", "traffic light", "trailer", "train"]