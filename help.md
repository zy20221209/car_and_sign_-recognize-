# 帮助文档

项目：自动驾驶相关
外观：PyQt5

数据集：UA-DETRAC（yolo格式）

训练集：8639张 验证集：2231张



## 项目介绍

项目名：my_project

项目代码：

| 代码文件       | 行数 | 大概功能               |
| -------------- | ---- | ---------------------- |
| ai_panel.py    | 285  | ai对话小窗             |
| bags.py        | 39   | 主窗口需要的所有包文件 |
| conf_window.py | 50   | 配置窗口               |
| detect_thread  | 40   | 多线程                 |
| help.md        |      | 帮助文档               |
| main.py        | 18   | 项目入口               |
| text_window.py | 28   | 文本窗口               |
| tts_manager.py | 39   | 语音播报音量，语速设置 |
| window.py      | 474  | 主窗口                 |

![image-20250707185705483](C:\Users\zhaoyue\AppData\Roaming\Typora\typora-user-images\image-20250707185705483.png)





### ai_panel.py

##### VoiceRecognitionThread类

| 函数 | 功能                     |
| ---- | ------------------------ |
| run  | 启动线程，并进行语音识别 |
| stop | 关闭该线程               |

##### AIPanel类

| 函数                     | 功能                                                        |
| ------------------------ | ----------------------------------------------------------- |
| **`set_ui`**             | 设置ai小窗内部的ui布局                                      |
| **`toggle_recognition`** | 切换语音识别的启动与停止状态                                |
| **`start_recognition`**  | 创建并启动语音识别线程                                      |
| **`change_txt`**         | 更新按钮文本提示，如“实时识别中”或“语音输入”                |
| **`stop_recognition`**   | 停止语音识别线程并清理资源                                  |
| **`handle_result`**      | 将语音识别结果插入到输入框中                                |
| **`broadcast`**          | 播放AI回复的语音内容                                        |
| **`eventFilter`**        | 监听输入框的键盘事件，实现 Shift+Enter 换行、Enter 发送功能 |
| **`sendMessage`**        | 发送用户输入给 AI，并显示对话内容                           |
| **`getAIResponse`**      | 调用 kimi API 获取 AI 回复内容                              |
| **`viewHistory`**        | 弹出对话历史窗口，展示当前会话的所有记录                    |

![image-20250707191652517](C:\Users\zhaoyue\AppData\Roaming\Typora\typora-user-images\image-20250707191652517.png)



### conf_window.py

ConfWindow类：调节文本转语音（TTS）的语速和音量设置

| 函数                | 功能                                       |
| ------------------- | ------------------------------------------ |
| **`__init__`**      | 初始化配置窗口，绑定主窗口和TTS管理器      |
| **`initUI`**        | 创建并布局配置界面的控件（语速、音量滑块） |
| **`update_speed`**  | 更新语速标签并设置TTS语速                  |
| **`update_volume`** | 更新音量标签并设置TTS音量                  |

![image-20250707193017202](C:\Users\zhaoyue\AppData\Roaming\Typora\typora-user-images\image-20250707193017202.png)



### detect_thread.py

##### DetectThread类：实现一个在后台线程中执行目标检测任务的线程类，并通过信号返回检测结果

| 函数           | 功能                                                 |
| -------------- | ---------------------------------------------------- |
| **`__init__`** | 初始化线程，传入检测所需的模型、图像、阈值和设备参数 |
| **`run`**      | 在子线程中执行图像检测任务，并发射检测结果信号       |



### tts_manager.py

##### TTSManager类：用于管理文本转语音的语速、音量设置及语音播放

| 函数               | 功能                                              |
| ------------------ | ------------------------------------------------- |
| **`get_instance`** | 确保TTSManager以单例模式运行，提供全局访问点      |
| **`__init__`**     | 初始化TTS引擎并设置初始语速和音量，防止重复初始化 |
| **`set_rate`**     | 设置TTS引擎的语速属性                             |
| **`get_rate`**     | 返回当前设置的语速值                              |
| **`get_volume`**   | 返回当前设置的音量值                              |
| **`speak`**        | 将给定文本转换为语音播放                          |



### window.py

##### Window类：用于自动驾驶项目，包含模型加载、图片检测、AI对话等功能的主窗口界面

| 函数                        | 功能                                                   |
| --------------------------- | ------------------------------------------------------ |
| __init__                    | 初始化主窗口，设置页面布局、模型配置等                 |
| set_model                   | 初始化图像、模型、设备及配置参数                       |
| set_ui                      | 设置窗口标题、几何尺寸，创建菜单栏和主体布局           |
| menu                        | 创建菜单栏，包括文件、设置、帮助等菜单，并添加相应操作 |
| conf                        | 显示配置窗口                                           |
| get_txt                     | 打开指定路径的文件                                     |
| get_help                    | 显示联系方式信息框                                     |
| window_body                 | 创建主窗口的布局和控件                                 |
| load_model                  | 加载YOLO模型文件，并更新相关信息                       |
| load_image                  | 加载图片文件，并在界面上显示                           |
| start_detection             | 开始用模型检测图片的主函数                             |
| handle_results              | 处理检测结果并显示                                     |
| simulate_large_model_advice | 生成基于检测结果的建议文本                             |
| aitask                      | 触发AI任务，处理输入文本                               |
| createNewPanel              | 创建新的AI对话面板                                     |
| viewCurrentHistory          | 查看当前对话的历史记录                                 |
| showAllPanels               | 显示所有对话窗口                                       |
| switchToPanel               | 切换到指定的对话窗口                                   |

