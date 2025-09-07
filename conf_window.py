# 导入所需的 PyQt5 模块：QWidget（窗口控件）、QVBoxLayout（垂直布局）、QLabel（标签）、QSlider（滑动条）
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QSlider

# 导入自定义模块 TTSManager，用于管理文本转语音（TTS）的功能
from tts_manager import TTSManager


# ConfWindow 类继承自 QWidget，表示一个配置窗口
class ConfWindow(QWidget):
    def __init__(self, main_window):
        # 调用父类 QWidget 的构造函数以初始化窗口
        super().__init__()

        # 保存主窗口对象的引用，方便后续与主窗口交互
        self.main_window = main_window

        # 获取 TTSManager 的单例实例，用于操作语音设置
        self.tts_manager = TTSManager.get_instance()

        # 初始化用户界面
        self.initUI()

    def initUI(self):
        # 设置窗口标题为“配置”
        self.setWindowTitle('配置')

        # 创建一个垂直布局管理器，用于排列窗口中的控件
        layout = QVBoxLayout()

        # ========== 语速设置部分 ==========

        # 获取当前语速值
        current_rate = self.tts_manager.get_rate()

        # 创建一个标签，显示当前语速值，例如 "Speed: 100"
        self.speed_label = QLabel(f"Speed: {current_rate}")

        # 将速度标签添加到布局中
        layout.addWidget(self.speed_label)

        # 创建一个水平滑动条控件用于调整语速
        self.speed_slider = QSlider()

        # 设置滑动条最小值为 50（单位可能是百分比或倍速）
        self.speed_slider.setMinimum(50)

        # 设置滑动条最大值为 300
        self.speed_slider.setMaximum(300)

        # 设置滑动条初始值为当前语速值
        self.speed_slider.setValue(current_rate)

        # 当滑动条值发生变化时，连接到 update_speed 方法进行更新处理
        self.speed_slider.valueChanged.connect(self.update_speed)

        # 将滑动条控件添加到布局中
        layout.addWidget(self.speed_slider)

        # ========== 音量设置部分 ==========

        # 获取当前音量值并乘以 10（因为 slider 只能处理整数，而音量可能为浮点数）
        current_volume = self.tts_manager.get_volume() * 10

        # 创建一个标签，显示当前音量值，保留一位小数，如 "Volume: 1.0"
        self.volume_label = QLabel(f"Volume: {current_volume / 10:.1f}")

        # 将音量标签添加到布局中
        layout.addWidget(self.volume_label)

        # 创建一个水平滑动条控件用于调整音量
        self.volume_slider = QSlider()

        # 设置滑动条最小值为 0
        self.volume_slider.setMinimum(0)

        # 设置滑动条最大值为 10
        self.volume_slider.setMaximum(10)

        # 设置滑动条初始值为当前音量值（已转换为整数）
        self.volume_slider.setValue(int(current_volume))

        # 当滑动条值发生变化时，连接到 update_volume 方法进行更新处理
        self.volume_slider.valueChanged.connect(self.update_volume)

        # 将滑动条控件添加到布局中
        layout.addWidget(self.volume_slider)

        # 将整个布局设置为该窗口的主布局
        self.setLayout(layout)

    # 当语速滑动条值变化时调用此方法
    def update_speed(self, value):
        # 更新速度标签的显示内容为当前滑动条的值
        self.speed_label.setText(f"Speed: {value}")

        # 调用 TTSManager 的 set_rate 方法，将新值应用到语音引擎中
        self.tts_manager.set_rate(value)

    # 当音量滑动条值变化时调用此方法
    def update_volume(self, value):
        # 将滑动条的整数值转换为浮点数（除以 10），以便设置实际音量
        volume = value / 10

        # 更新音量标签的显示内容，保留一位小数
        self.volume_label.setText(f"Volume: {volume:.1f}")

        # 调用 TTSManager 的 set_volume 方法，将新值应用到语音引擎中
        self.tts_manager.set_volume(volume)