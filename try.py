# settings_panel.py

# 导入所需的PyQt5模块，QWidget(窗口控件)、QVBoxLayout(垂直布局)，QLabel(标签)，QSlider(滑动条)
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QSlider
# 导入自定义模块TTSManager，用于管理文本转语音（TTS）的功能
from tts_manager import TTSManager

# ConfWindow类继承自QWidget,表示一个配置窗口
class ConfWindow(QWidget):
    def __init__(self,main_window):
        # 调用父类QWidget的构造函数以初始化窗口
        super().__init__()
        # 保存主窗口对象的引用，方便后续与主窗口交互
        self.main_window=main_window
        # 获取TTSManager的单例实例，用于操作语音设置
        self.tts_manager = TTSManager.get_instance()
        # 初始化界面
        self.initUI()

    def initUI(self):
        # 设置窗口标题为“配置”
        self.setWindowTitle('配置')
        # 创建一个垂直布局管理器，用于排列窗口中的控件
        layout = QVBoxLayout()

        # 语速设置
        current_rate = self.tts_manager.get_rate()
        self.speed_label = QLabel(f"Speed: {current_rate}")
        layout.addWidget(self.speed_label)

        self.speed_slider = QSlider()
        self.speed_slider.setMinimum(50)
        self.speed_slider.setMaximum(300)
        self.speed_slider.setValue(current_rate)
        self.speed_slider.valueChanged.connect(self.update_speed)
        layout.addWidget(self.speed_slider)

        # 音量设置
        current_volume = self.tts_manager.get_volume() * 10
        self.volume_label = QLabel(f"Volume: {current_volume / 10:.1f}")
        layout.addWidget(self.volume_label)

        self.volume_slider = QSlider()
        self.volume_slider.setMinimum(0)
        self.volume_slider.setMaximum(10)
        self.volume_slider.setValue(int(current_volume))
        self.volume_slider.valueChanged.connect(self.update_volume)
        layout.addWidget(self.volume_slider)

        self.setLayout(layout)

    def update_speed(self, value):
        self.speed_label.setText(f"Speed: {value}")
        self.tts_manager.set_rate(value)

    def update_volume(self, value):
        volume = value / 10
        self.volume_label.setText(f"Volume: {volume:.1f}")
        self.tts_manager.set_volume(volume)