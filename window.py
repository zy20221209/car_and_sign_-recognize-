# window.py

# 主窗口

# 一次性导入各种包
from bags import *

CLASS_NAMES=None

CLASS_sign=['Green Light', 'Red Light', 'Speed Limit 10', 'Speed Limit 100',
              'Speed Limit 110', 'Speed Limit 120', 'Speed Limit 20', 'Speed Limit 30', 
              'Speed Limit 40', 'Speed Limit 50', 'Speed Limit 60', 'Speed Limit 70', 
              'Speed Limit 80', 'Speed Limit 90', 'Stop']

CLASS_bdd=["car", "bus", "truck", "person", "bicycle", "motorcycle", "traffic sign", "traffic light", "trailer", "train"]

CLASS_car=['cyclist', 'e-scooter', 'person', 'vehicles']

# 主页面
class Window(QMainWindow):
    def __init__(self):
        # 调用父类的构造函数，初始化基类部分
        super().__init__()
        # 页面布局
        self.set_ui()
        # 模型配置
        self.set_model()
        # ai对话面板
        self.panel=None
        # 存储所有ai对话面板
        self.panels=[]
        # 当前激活的ai对话面板
        self.current_panel=None
        # 当前大语言模型
        self.big_model="kimi"

    
    # 配置模型相关
    def set_model(self):
        # 初始化原始图像为None，用于存储加载的图片
        self.orig_image=None
        # 初始化模型为None，后续根据用户选择加载具体模型
        self.model=None
        # 判断是否可以使用GPU进行加速，若可以则device设置为'cuda'，否则为'cpu'
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        # 置信度阈值，用于过滤检测结果，默认为0.5
        # self.conf_thres = 0.5
        self.conf_thres = 0.1
        
        
        # IOU（交并比）阈值，用于非极大值抑制算法，默认为0.45
        # self.iou_thres = 0.45
        self.iou_thres = 0.1

    # 布局相关
    def set_ui(self):
        # 页面标题
        self.setWindowTitle('车辆与标识检测系统')
        # self.setGeometry(200, 200, 1400, 900)
        self.setGeometry(300, 300, 2000, 1200)
        # 菜单部分
        self.menu()
        # 页面主体
        self.window_body()

    # 菜单相关
    def menu(self):
        # 添加菜单栏
        menubar=self.menuBar()

        # 文件菜单
        files_menu=menubar.addMenu('文件')


        # 设置菜单
        settings_menu=menubar.addMenu('设置')

        # 创建‘配置’对象
        conf_action=QAction('配置',self)
        conf_action.triggered.connect(self.conf)
        settings_menu.addAction(conf_action)


        # 帮助菜单
        help_menu=menubar.addMenu('帮助')

        # 创建‘联系我们’对象
        contact_action=QAction('联系我们',self)
        # 连接方法
        contact_action.triggered.connect(self.get_help)
        # 添加到菜单
        help_menu.addAction(contact_action)

        # 创建‘拓展文档’对象
        txt_action=QAction('拓展文档',self)
        txt_action.triggered.connect(self.get_txt)
        help_menu.addAction(txt_action)



    def conf(self):
        # 创建配置页面
        self.conf_window=ConfWindow(self)
        # 展示配置页面
        self.conf_window.show()


    # def get_txt(self):
    #     # 创建配置页面
    #     self.conf_window=TxtWindow(self)
    #     # 展示配置页面
    #     self.conf_window.show()

    def get_txt(self):
        # 文件路径，请根据实际情况修改
        file_path = "help.md"  # Windows示例路径
        
        try:
            # 使用subprocess.Popen来打开文件
            # 对于Windows，可以简单地传递文件名给'start'命令
            # 对于macOS和Linux，通常使用'open'和'xdg-open'命令分别
            if sys.platform == "win32":
                subprocess.Popen(["start", file_path], shell=True)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", file_path])
            else:
                # 假设为Linux
                subprocess.Popen(["xdg-open", file_path])
        except Exception as e:
            print(f"无法打开文件: {e}")


    def get_help(self):
        #  '联系我们', '您的联系方式\n例如: \n邮箱: example@example.com\n电话: +86-123-4567-8901'
        title='联系我们'
        content='邮箱: 3278934211@qq.com'
        QMessageBox.about(self, title, content)




    # 主页面主体
    def window_body(self):
        # 创建创建了一个 QWidget 实例，作为主窗口的“中心部件”
        central_widget = QWidget()
        # 将创建的 central_widget 设置为主窗口的中心区域
        self.setCentralWidget(central_widget)


        # 整个左侧区域垂直布局
        left_layout = QVBoxLayout()

        # 设置图像显示区域的文字，大小，边框
        self.image_label = QLabel("图像显示区域")
        self.image_label.setFixedSize(1200, 800)
        self.image_label.setStyleSheet("border: 1px solid gray; background-color: #f0f0f0;")
        # 文字居中对齐
        self.image_label.setAlignment(Qt.AlignCenter)

        # 信息面板区域
        self.info_widget=QWidget(self)
        # 信息面板内部垂直布局
        info_layout=QVBoxLayout(self.info_widget)

        self.info_model_road=QLabel("模型路径: ")
        self.info_model_name=QLabel("模型名称: ")
        info_layout.addWidget(self.info_model_road)
        info_layout.addWidget(self.info_model_name)
        self.info_img_road=QLabel("图片路径: ")
        self.info_img_name=QLabel("图片名称: ")
        info_layout.addWidget(self.info_img_road)
        info_layout.addWidget(self.info_img_name)


        # 左侧区域(图像显示区域,信息面板区域垂直布局)
        left_layout.addWidget(self.image_label)
        left_layout.addWidget(self.info_widget)



        # 整个右侧区域内部垂直布局
        right_layout = QVBoxLayout()

        # 检测设置区域,垂直分布
        controls_layout = QVBoxLayout()
        # 控制按钮
        self.load_model_btn = QPushButton("选择并加载模型")
        self.load_img_btn = QPushButton("加载图片")
        self.detect_btn = QPushButton("开始检测")
        # 连接信号与槽函数
        self.load_model_btn.clicked.connect(self.load_model)
        self.load_img_btn.clicked.connect(self.load_image)
        self.detect_btn.clicked.connect(self.start_detection)
        # 在加载图片和模型前,检测按钮不能点击
        self.detect_btn.setEnabled(False)
        # 控制面板布局
        # 检测设置区域标题
        control_group = QGroupBox("检测设置")
        control_group.setLayout(controls_layout)
        controls_layout.addWidget(self.load_model_btn)
        controls_layout.addWidget(self.load_img_btn)
        controls_layout.addWidget(self.detect_btn)
        controls_layout.addStretch()  # 防止控件压缩

        
        # ai区域标题
        suggestion_label = QLabel("大模型建议：")

        # ai按钮区域,水平分布
        ai_control_layout=QHBoxLayout()
        # 新建对话按钮
        new_dialog_btn=QPushButton("新建对话")
        new_dialog_btn.clicked.connect(self.createNewPanel)
        # # 查看历史记录按钮
        # view_histroy_btn=QPushButton("查看历史记录")
        # view_histroy_btn.clicked.connect(self.viewCurrentHistory)
        # change_model_btn=QPushButton(f"{self.big_model} 切换大语言模型")
        change_model_btn=QPushButton("切换大语言模型")
        change_model_btn.clicked.connect(self.change_model)
        # 查看以往对话窗口按钮
        view_all_btn=QPushButton("查看以往窗口")
        view_all_btn.clicked.connect(self.showAllPanels)
        # 水平布局
        ai_control_layout.addWidget(new_dialog_btn)
        # ai_control_layout.addWidget(view_histroy_btn)
        ai_control_layout.addWidget(change_model_btn)
        ai_control_layout.addWidget(view_all_btn)

        # ai对话区域,垂直布局
        self.ai_container=QVBoxLayout()


        # 主体右侧区域(ai区域标题,对话区域,ai按钮区域,检测设置区域垂直布局)
        right_layout.addWidget(suggestion_label)
        right_layout.addLayout(self.ai_container)
        right_layout.addLayout(ai_control_layout)
        
        right_layout.addWidget(control_group)




        # 主布局 - 左右两区域水平布局
        main_layout = QHBoxLayout()
        main_layout.addLayout(left_layout, stretch=1)
        main_layout.addLayout(right_layout, stretch=1)


        # 将整个设置到中心部件
        central_widget.setLayout(main_layout)


    # 加载模型文件
    def load_model(self):
        # 打开文件对话框让用户选择YOLO模型文件，过滤器设置为支持的模型文件类型
        path, _ = QFileDialog.getOpenFileName(self, "选择YOLO模型文件", "", "模型文件 (*.pt *.onnx *.yaml)")
        # 如果用户没有选择任何文件，则直接返回
        if not path:
            return
        try:
            # 更新模型信息
            self.info_model_road.setText(f"图片路径：{path}")
            name=path.split('/')[-1]
            self.info_model_name.setText(f"图片名称：{name}")
            global CLASS_NAMES
            if name=="sign_100.pt":
                CLASS_NAMES=CLASS_sign
            elif name=="bdd.pt":
                CLASS_NAMES=CLASS_bdd
            elif name=="car.pt":
                CLASS_NAMES=CLASS_car
            # 尝试加载用户选择的模型文件
            self.model = YOLO(path)
            # 加载成功后，启用开始检测按钮
            self.detect_btn.setEnabled(True)
            # 显示信息提示框，告知用户模型加载成功
            QMessageBox.information(self, "模型加载", f"模型加载成功：{path}")
        except Exception as e:
            # 若在尝试加载模型时发生异常，则捕获该异常
            # 显示错误提示框，告知用户模型加载失败，并显示具体的错误信息
            QMessageBox.critical(self, "加载失败", f"模型加载失败:\n{str(e)}")
            # 模型加载失败后，重置模型变量为None
            self.model = None
            # 禁用开始检测按钮，直到有有效的模型被加载
            self.detect_btn.setEnabled(False)

    # 加载图片文件
    def load_image(self):
        # 打开文件选择对话框，让用户选择图片文件，支持png、jpg、jpeg格式
        fname, _ = QFileDialog.getOpenFileName(self, "选择图片", "", "Images (*.png *.jpg *.jpeg)")
        
        # 如果用户选择了有效文件路径（fname非空）
        if fname:
            # 更新图片信息
            self.info_img_road.setText(f"图片路径：{fname}")
            self.info_img_name.setText(f"图片名称：{fname.split('/')[-1]}")
    
            # 使用OpenCV读取图片文件，存储到self.orig_image中
            self.orig_image = cv2.imread(fname)
            
            # 检查是否成功读取图像，如果失败则弹出警告并返回
            if self.orig_image is None:
                QMessageBox.warning(self, "错误", "图片加载失败，请选择有效图片文件。")
                return
            
            # 将BGR格式的图像转换为RGB格式，以便在Qt界面中正确显示颜色
            rgb_image = cv2.cvtColor(self.orig_image, cv2.COLOR_BGR2RGB)
            
            # 获取图像的高度、宽度和通道数
            h, w, ch = rgb_image.shape


            # 将NumPy数组封装为QImage对象，用于在Qt控件中显示
            # 参数分别是：图像数据、宽度、高度、每行字节数、图像格式
            qimg = QImage(rgb_image.data, w, h, ch * w, QImage.Format_RGB888)
            
            # 将QImage转为QPixmap，并缩放以适应image_label的大小，保持纵横比
            self.image_label.setPixmap(QPixmap.fromImage(qimg).scaled(
                self.image_label.size(), Qt.KeepAspectRatio))

            

    # 开始用模型检测图片
    def start_detection(self):
        # if self.current_panel:
        #     self.advice_box=
        # 检查是否有原始图像加载，如果没有则提示用户先加载图片
        if self.orig_image is None:
            QMessageBox.warning(self, "警告", "请先加载图片！")
            return
        
        # 检查模型是否已加载，如果没有则提示用户先加载模型
        if self.model is None:
            QMessageBox.warning(self, "警告", "请先加载模型！")
            return
        
        # 禁用“开始检测”按钮，防止重复点击
        self.detect_btn.setEnabled(False)
        
        # # 在建议框中显示提示信息，表示正在执行检测任务
        # self.advice_box.setText("正在检测，请稍候...")

        # 创建一个DetectThread线程对象，传入当前模型、图像、阈值及设备信息
        # 该线程负责执行实际的检测任务，避免阻塞主线程导致UI无响应
        self.detect_thread = DetectThread(self.model, self.orig_image, self.conf_thres, self.iou_thres, self.device)
        
        # 连接线程的结果信号(results_ready)到handle_results槽函数，用于处理检测结果
        self.detect_thread.results_ready.connect(self.handle_results)
        
        # 启动检测线程
        self.detect_thread.start()

    # 处理检测后的结果
    def handle_results(self, results, image_with_boxes):
        # 重新启用“开始检测”按钮，允许用户再次进行检测操作
        self.detect_btn.setEnabled(True)
        
        # 检查检测结果和包含框的图像是否有效。如果任一为空，则显示错误信息并返回
        if results is None or image_with_boxes is None:
            QMessageBox.critical(self, "错误", "检测过程中出现错误！")
            return
        
        # 初始化一个列表用于存储检测到的信息
        detected_info = []

        # 遍历所有的检测结果
        for result in results:
            boxes = result.boxes
            
            # 如果没有检测框数据，则跳过当前结果
            if boxes is None:
                continue

            # 获取检测框的数据（坐标、置信度、类别ID），并转换为NumPy数组以便处理
            boxes_data = boxes.xyxy.cpu().numpy()
            conf_data = boxes.conf.cpu().numpy()
            cls_data = boxes.cls.cpu().numpy().astype(int)

            # 对于每一个检测框
            for i in range(len(boxes_data)):
                # 解析边界框的坐标，并将它们转换为整数
                x1, y1, x2, y2 = map(int, boxes_data[i])
                
                # 获取当前检测框的置信度和类别ID
                conf = conf_data[i]
                cls_id = cls_data[i]

                # 根据类别ID获取标签名称，如果类别ID超出预定义的CLASS_NAMES范围，则标记为"unknown"
                label = CLASS_NAMES[cls_id] if cls_id < len(CLASS_NAMES) else "unknown"

                # 在原始图像上绘制边界框和标签文本
                # cv2.rectangle(image_with_boxes, (x1, y1), (x2, y2), (0, 255, 0), 2)
                # cv2.putText(image_with_boxes, f"{label} {conf:.2f}", (x1, y1 - 5),
                #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

                # 假设x1, y1, x2, y2是边界框的坐标，label是类别字符串，conf是置信度
                # 定义一些参数
                font_scale = 0.8 # 根据需要调整字体大小
                font_thickness = 2
                font = cv2.FONT_HERSHEY_SIMPLEX

                # 计算文本尺寸
                label_text = f"{label} {conf:.2f}"
                (text_width, text_height), baseline = cv2.getTextSize(label_text, font, font_scale, font_thickness)

                # 绘制半透明矩形作为标签背景
                bbox_coords_label_bg = (x1, y1 - text_height - 10), (x1 + text_width + 5, y1)
                overlay = image_with_boxes.copy()
                cv2.rectangle(overlay, bbox_coords_label_bg[0], bbox_coords_label_bg[1], (255, 0, 0), -1)  # 黑色填充
                alpha = 0.8  # 设置透明度
                image_with_boxes = cv2.addWeighted(overlay, alpha, image_with_boxes, 1 - alpha, 0)

                # 绘制边界框
                cv2.rectangle(image_with_boxes, (x1, y1), (x2, y2), (255, 0, 0), 2)  # 使用红色细线框

                # 在图像上添加文本
                cv2.putText(image_with_boxes, label_text, (x1 + 5, y1 - 5), font, font_scale, (255, 255, 255), font_thickness, lineType=cv2.LINE_AA)



                # 将检测到的对象信息添加到detected_info列表中，格式化字符串便于后续使用或展示
                detected_info.append(f"{label}({conf:.2f}) [{x1},{y1},{x2},{y2}]")

        # 将带有检测框的图像从BGR格式转换为RGB格式，以适应Qt的显示需求
        rgb_image = cv2.cvtColor(image_with_boxes, cv2.COLOR_BGR2RGB)
        
        # 获取图像的高度、宽度和通道数
        h, w, ch = rgb_image.shape
        
        # 将RGB图像数据封装为QImage对象
        qimg = QImage(rgb_image.data, w, h, ch * w, QImage.Format_RGB888)
        
        # 设置image_label控件显示图像，并根据控件大小调整图像尺寸保持纵横比
        self.image_label.setPixmap(QPixmap.fromImage(qimg).scaled(
            self.image_label.size(), Qt.KeepAspectRatio))

        # 调用模拟大模型建议函数，基于检测信息生成建议文本
        advice = self.simulate_large_model_advice(detected_info)
        

    # 整合数据，生成问题
    def simulate_large_model_advice(self, detected_list):
        # 如果检测列表为空，则返回建议检查图片质量或调整阈值的信息
        if not detected_list:
            return "未检测到任何目标，建议检查图片质量或调整阈值。"

        # 初始化包含检测信息的建议文本开头
        advice_lines = ["检测到以下目标："]
        
        # 遍历检测列表中的每个项目，并将其格式化后添加到advice_lines列表中
        for item in detected_list:
            advice_lines.append(f" - {item}")


        # 将所有检测信息连接成单个字符串，并附加请求路况建议的提示
        input_text = "\n".join(advice_lines) + "\n请基于以上检测结果，给出路况建议。"

        # 调用aitask函数，传入input_text以获取基于检测结果的大模型建议
        res = self.aitask(input_text)

        # 返回AI生成的建议文本
        return res
    

    def aitask(self, data):
        if self.panel==None:
            self.createNewPanel()
        self.current_panel.input_box.setText(data)
        self.current_panel.sendMessage()       

    # 新建对话
    def createNewPanel(self):
        if self.current_panel:
            self.current_panel.hide()
        # 对话id（第几个对话）
        panel_id=len(self.panels)+1
        # 通过对话id，调用ai对话类,生成对话对象
        panel=AIPanel(panel_id)
        self.panel=panel
        # 用列表存储每个对象
        self.panels.append(panel)
        # 展示对话窗口
        panel.show()
        self.ai_container.addWidget(panel)
        self.current_panel = panel

    # 查看历史记录
    def viewCurrentHistory(self):
        if self.current_panel:
            self.current_panel.viewHistory()

    def change_model(self):
        model_options=["kimi","豆包","deepseek","自定义"]
        selected_model, ok = QInputDialog.getItem(
            self,
            "切换模型",
            "请选择要使用的模型：",
            model_options,
            editable=False
        )
        # 用户取消操作
        if not ok or not selected_model:
            return 
        
        # 用户选择了对应的大语言模型并确认
        if ok and selected_model:
            if selected_model=="kimi":
                conf.base_url="https://api.moonshot.cn/v1"
                conf.api_key="sk-hGzOxTsDKmmDWrxcIQID6XnDy1eZ3E3TeKuwtqOiwFopTxXe"
                conf.model="moonshot-v1-8k"
            elif selected_model=="豆包":
                conf.base_url="https://ark.cn-beijing.volces.com/api/v3"
                conf.api_key="aaa532e8-30dd-4c22-b37d-a3e4560ee2eb"
                conf.model="doubao-1-5-pro-256k-250115"
            elif selected_model=="deepseek":
                conf.base_url="https://ark.cn-beijing.volces.com/api/v3"
                conf.api_key="4bf8740f-42c4-44f3-b1e1-da9a424d4f77"
                conf.model="deepseek-r1-250528"    
            elif selected_model=="自定义":
                dialog=CustomModelDialog(self)
                if dialog.exec_() == QDialog.Accepted:
                    conf.base_url = dialog.base_url
                    conf.api_key = dialog.api_key
                    conf.model = dialog.model_name
                else:
                    # 如果用户取消，则恢复之前的模型
                    QMessageBox.warning(self, "操作取消", "未配置自定义模型，保持原有设置。")
                    return  
            
    # 查看以往对话窗口
    def showAllPanels(self):
        # 新建窗口（可能为弹出式）
        dialog=QDialog(self)
        # 标题
        dialog.setWindowTitle("以往对话窗口")
        # 尺寸
        dialog.resize(400,500)
        # 垂直布局
        layout=QVBoxLayout()
        list_widget=QListWidget()
        for i, p in enumerate(self.panels):
            item = QListWidgetItem(f"对话 {p.panel_id}")
            item.setData(Qt.UserRole, p)
            list_widget.addItem(item)
        list_widget.itemDoubleClicked.connect(lambda item: self.switchToPanel(item.data(Qt.UserRole)))
        layout.addWidget(list_widget)

        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)

        dialog.setLayout(layout)
        dialog.exec_()
        
    # 切换对话窗口
    def switchToPanel(self, panel):
        # 清空当前容器
        while self.ai_container.count():
            item = self.ai_container.takeAt(0)
            if item.widget():
                item.widget().hide()
        panel.show()
        self.ai_container.addWidget(panel)
        self.current_panel = panel
