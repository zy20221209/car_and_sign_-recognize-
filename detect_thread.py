# detect_thread.py


# 从 PyQt5.QtCore 导入 Qt（用于标志位）、QThread（多线程）和 pyqtSignal（信号机制）
from PyQt5.QtCore import  QThread, pyqtSignal



# 定义一个继承自 QThread 的新类 DetectThread，用于在后台线程中执行检测任务。
class DetectThread(QThread):
    # 定义一个信号 results_ready，当检测结果准备好时会发射这个信号。它携带两个参数：检测结果和带有边界框的图像。
    results_ready = pyqtSignal(object, object)  # (result_list, image_with_boxes)

    def __init__(self, model, image, conf_thres, iou_thres, device):
        # 调用父类 QThread 的构造函数进行初始化。
        super().__init__()
        # 将传入的模型、图像、置信度阈值、IOU（交并比）阈值和设备信息保存为实例变量。
        self.model = model  # 模型实例，例如 YOLOv8 模型。
        self.image = image  # 需要处理的输入图像。
        self.conf_thres = conf_thres  # 置信度阈值，用于过滤低置信度的检测结果。
        self.iou_thres = iou_thres  # IOU 阈值，用于非极大值抑制(NMS)，以去除重叠的边界框。
        self.device = device  # 设备信息，如 'cpu' 或 'cuda'，指定了模型运行的位置。

    def run(self):
        try:
            # 创建输入图像的一个副本，避免对原始数据进行修改。
            img = self.image.copy()
            # 使用给定的模型对图像进行预测，注意这里将参数名称从 conf_thres 改为了 conf，iou_thres 改为了 iou。
            # 参数包括图像 img，置信度阈值 conf，IOU 阈值 iou，以及设备信息 device。
            results = self.model(img,
                                 conf=self.conf_thres,
                                 iou=self.iou_thres,
                                 device=self.device)
            # 发射 results_ready 信号，传递检测结果和标记了边界框的图像。
            self.results_ready.emit(results, img)
        except Exception as e:
            # 如果检测过程中发生任何异常，打印错误信息。
            print(f"检测错误: {str(e)}")
            # 并且发射 results_ready 信号，但这次传递的是 None, 表示发生了错误。
            self.results_ready.emit(None, None)
