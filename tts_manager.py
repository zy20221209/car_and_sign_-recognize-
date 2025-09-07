# tts_manager.py

import pyttsx3
class TTSManager:
    _instance = None
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = TTSManager()
        return cls._instance

    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        self.engine = pyttsx3.init()
        # 获取当前配置的语速和音量
        self.rate = self.engine.getProperty('rate')
        self.volume = self.engine.getProperty('volume')
        self._initialized = True

    def set_rate(self, rate):
        self.rate = rate
        self.engine.setProperty('rate', rate)

    def set_volume(self, volume):
        self.volume = volume
        self.engine.setProperty('volume', volume)

    def get_rate(self):
        return self.rate

    def get_volume(self):
        return self.volume

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()