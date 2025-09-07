# ai_panel.py



# 从 PyQt5.QtWidgets 导入常用控件，包括应用程序、窗口、标签、按钮等
from PyQt5.QtWidgets import (
    QWidget, QPushButton, QVBoxLayout,
    QHBoxLayout, QDialog,
     QTextEdit,QTextBrowser
)



# 从 PyQt5.QtCore 导入 Qt（用于标志位）、QThread（多线程）和 pyqtSignal（信号机制）
from PyQt5.QtCore import Qt



# 导入openai
from openai import OpenAI



from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTextBrowser, QTextEdit, QApplication


import pyaudio
from vosk import Model, KaldiRecognizer
import json

from tts_manager import TTSManager

import conf

# 子线程类：用于语音识别
class VoiceRecognitionThread(QThread):
    # 语言识别按钮何时改变的信号
    change_txt=pyqtSignal(str)
    # 自定义信号，用于返回识别结果
    result_ready = pyqtSignal(str)
    def __init__(self):
        super().__init__()
        self._is_running = True  # 添加一个标志位来控制循环
    def run(self):


        model = Model('vosk-model-small-cn-0.22')
        # model = Model('vosk-model-cn-0.22')
        # model = Model(conf.resource_path('vosk-model-cn-0.22'))
        p = pyaudio.PyAudio()
        stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=4000
        )

        recognizer = KaldiRecognizer(model, 16000)
        print('开始实时识别')
        # 发出程序启动信号
        self.change_txt.emit('实时识别中')
        import time

        start_time = time.time()  # 记录开始时间
        duration = 10  # 设定持续时间为10秒

        try:
            while self.isRunning():
                if time.time()-start_time>=duration:
                    break
                data = stream.read(4000)
                if recognizer.AcceptWaveform(data):
                    result = recognizer.Result()
                    text = json.loads(result)['text'].replace(' ', '')
                    if text:
                        self.result_ready.emit(text)  # 发送识别结果
        except Exception as e:
            print("语音识别错误:", e)
        finally:
            stream.stop_stream()
            stream.close()
        p.terminate()
        self.change_txt.emit('语言输入')
        
    def stop(self):
            self._is_running = False  # 设置标志位为False以退出循环
            self.quit()  # 结束线程
            self.wait()  # 等待线程真正结束



# ai对话小窗
class AIPanel(QWidget):
    def __init__(self, panel_id, parent=None):
        super().__init__(parent)
        # 获取当前对话id
        self.panel_id=panel_id
        # 初始化上下文记录
        self.messages=[]
        # 初始化语音识别线程
        self.voice_thread=None
        self.set_ui()
        self.ai_reply="您好，我是语音助手"

    # 对话小窗布局
    def set_ui(self):

        # 整个对话窗口垂直布局
        layout=QVBoxLayout()


        # 对话显示区域
        self.text_area=QTextBrowser()
        layout.addWidget(self.text_area)

        # 输入框区域
        self.input_box=QTextEdit()
        # 微提示文字
        self.input_box.setPlaceholderText("按 Shift+Enter 换行， Enter 发送\n注意每分钟最发送三次")
        # 监听input_box控件的事件，如鼠标点击、按键等
        self.input_box.installEventFilter(self)
        layout.addWidget(self.input_box)

        # 语音按钮
        btn_voice_layout=QHBoxLayout()

        self.identify_btn=QPushButton("语音输入")
        # 绑定语音输入函数
        self.identify_btn.clicked.connect(self.toggle_recognition)

        broadcast_btn=QPushButton("播放ai回复")
        # 绑定语言播放按钮
        broadcast_btn.clicked.connect(self.broadcast)

        btn_voice_layout.addWidget(self.identify_btn)
        btn_voice_layout.addWidget(broadcast_btn)
        layout.addLayout(btn_voice_layout)

        # 按钮（水平布局）
        btn_layout=QHBoxLayout()
        # 发送按钮
        send_btn=QPushButton("发送")
        # 绑定发送函数
        send_btn.clicked.connect(self.sendMessage)
        # 查看本窗历史按钮
        view_history_btn=QPushButton("查看本窗历史")
        # 绑定查看函数
        view_history_btn.clicked.connect(self.viewHistory)

        btn_layout.addWidget(send_btn)
        btn_layout.addWidget(view_history_btn)

        layout.addLayout(btn_layout)

        # 设置整个布局
        self.setLayout(layout)

    # 语音识别相关函数

    def toggle_recognition(self):
        if self.voice_thread is None or not self.voice_thread.isRunning():
            self.identify_btn.setText("程序启动中，请稍等")
            self.start_recognition()
        else:
            self.stop_recognition()
            self.identify_btn.setText("语音输入")
    def start_recognition(self):
        self.voice_thread = VoiceRecognitionThread()
        self.voice_thread.change_txt.connect(self.change_txt)
        self.voice_thread.result_ready.connect(self.handle_result)
        self.voice_thread.start()
        
    def change_txt(self,change):
        if change=='实时识别中':
            self.identify_btn.setText("实时识别中")
        else:
            self.identify_btn.setText("语音输入")

    def stop_recognition(self):
        if self.voice_thread and self.voice_thread.isRunning():
            self.voice_thread.stop()
            self.voice_thread=None
            self.identify_btn.setText("语言输入")

    def handle_result(self, text):
        
        self.input_box.append(f"{text}")




    def broadcast(self):
        TTSManager.get_instance().speak(self.ai_reply)


    # 监听键盘事件
    def eventFilter(self, obj, event):
        # 检查事件源是否是我们关心的输入框，并且事件类型是按键事件
        if obj == self.input_box and event.type() == event.KeyPress:
            # 检查按下的键是否是回车键（包括主键盘上的 Enter 和数字键盘上的 Enter）
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                # 检查是否同时按下了 Shift 键
                if event.modifiers() & Qt.ShiftModifier:
                    # 如果按下了 Shift + Enter，则在输入框中插入一个新行
                    self.input_box.insertPlainText("\n")
                    # 返回 True 表示事件已被处理，不再传递给其他处理器
                    return True
                else:
                    # 如果仅按下了 Enter 键，则调用 sendMessage 方法发送消息
                    self.sendMessage()
                    # 返回 True 表示事件已被处理
                    return True
        # 如果事件不是我们感兴趣的，或者没有匹配任何条件，则将事件传递给父类的 eventFilter 处理
        return super().eventFilter(obj, event)

    # 发送问题给ai
    def sendMessage(self):
        # 获取输入框中用户的内容
        user_input=self.input_box.toPlainText().strip()
        # 用户没有输入内容，不做反应
        if not user_input:
            return 
        # 将用户输入内容保存在列表中
        self.messages.append({"role":"user","content":user_input})
        # 展示用户对话内容
        self.text_area.append(f"<b>你：</b> {user_input}")
        # 获取ai回复
        ai_reply=self.getAIResponse()
        self.ai_reply=ai_reply
        # 将ai回复内容保存在列表中
        self.messages.append({"role":"assistant","content":ai_reply})
        # 展示ai回复内容
        self.text_area.append(f"<b>AI:</b> {ai_reply}")
        # 清空输入框
        self.input_box.clear()
    
    def getAIResponse(self):
        try:

            # # 配置好kimiapi账户信息：密钥
            # client=OpenAI(
            #     api_key="sk-hGzOxTsDKmmDWrxcIQID6XnDy1eZ3E3TeKuwtqOiwFopTxXe",
            #     base_url="https://api.moonshot.cn/v1"
            # )
            # # 设置kimi模型版本，和上下文信息，并获取回复内容
            # response=client.chat.completions.create(
            #     model="moonshot-v1-8k",
            #     messages=self.messages
            # )

            # client = OpenAI(
            #     # 此为默认路径，您可根据业务所在地域进行配置
            #     base_url="https://ark.cn-beijing.volces.com/api/v3",
            #     # 从环境变量中获取您的 API Key
            #     api_key="aaa532e8-30dd-4c22-b37d-a3e4560ee2eb",
            # )
            # # 设置豆包模型版本，和上下文信息，并获取回复内容
            # response=client.chat.completions.create(
            #     model="doubao-1-5-pro-256k-250115",
            #     messages=self.messages
            # )
            client = OpenAI(
                # 此为默认路径，您可根据业务所在地域进行配置
                base_url=conf.base_url,
                # 从环境变量中获取您的 API Key
                api_key=conf.api_key,
            )
            # 设置豆包模型版本，和上下文信息，并获取回复内容
            response=client.chat.completions.create(
                model=conf.model,
                messages=self.messages
            )
            # 返回回复内容
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"调用API失败：{str(e)}"
        
    # 查看对话历史记录
    def viewHistory(self):
        # 创建对话框窗口 （可能为弹出式的窗口）
        dialog=QDialog(self)
        # 历史记录标题
        dialog.setWindowTitle(f"对话 {self.panel_id} 历史记录")
        # 设置窗口大小
        dialog.resize(700,500)
        # 垂直布局
        layout=QVBoxLayout()
        # 只读模式
        history_text=QTextEdit()
        history_text.setReadOnly(True)


        
        # 遍历当前窗口对话所有内容
        for msg in self.messages:
            role="你" if msg["role"]=="user" else "AI"
            # 获取内容
            content=msg['content']
            # 保存为历史记录
            history_text.append(f"<b>{role}:</b> {content}")
            # 分隔符分隔，视觉友好
            history_text.append("-"*50)
        layout.addWidget(history_text)
        # 关闭按钮
        close_btn=QPushButton("关闭")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)

        dialog.setLayout(layout)
        dialog.exec_()
