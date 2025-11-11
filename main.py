# main.py
# -*- coding: utf-8 -*-
"""
AutoFinderApp v2
功能：
1. 输入查找目标
2. 保存到本地文件（config.json）
3. 模拟页面滑动与识别
"""

import json, os, random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.core.text import LabelBase

CONFIG_FILE = "config.json"



class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.scrolling = False
        self.target_text = ""
        # 注册中文字体
        LabelBase.register(name="SimHei", fn_regular="C:\Windows\Fonts\simsun.ttc")  # 替换为你找到的字体路径
        self.load_config()

    # -------------------------------
    # 1️⃣ 加载配置文件
    # -------------------------------
    def load_config(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.target_text = data.get("target", "")
                    self.ids.target_input.text = self.target_text
                    self.ids.status_label.text = f"[color=aaaaaa]已加载目标: {self.target_text}[/color]"
            except Exception as e:
                self.ids.status_label.text = f"[color=ff4444]配置加载失败: {e}[/color]"

    # -------------------------------
    # 2️⃣ 保存用户输入
    # -------------------------------
    def save_target(self):
        self.target_text = self.ids.target_input.text.strip()
        if not self.target_text:
            self.ids.status_label.text = "[color=ff4444]请输入要查找的内容[/color]"
            return
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"target": self.target_text}, f, ensure_ascii=False, indent=2)
        self.ids.status_label.text = f"[color=44ff44]已保存目标: {self.target_text}[/color]"

    # -------------------------------
    # 3️⃣ 启动与停止搜索
    # -------------------------------
    def start_search(self):
        self.target_text = self.ids.target_input.text.strip()
        if not self.target_text:
            self.ids.status_label.text = "[color=ff4444]请输入要查找的内容[/color]"
            return

        self.ids.status_label.text = f"[color=44ff44]开始查找: {self.target_text}[/color]"
        self.scrolling = True
        Clock.schedule_interval(self.simulate_scroll, 1)

    def stop_search(self):
        self.scrolling = False
        Clock.unschedule(self.simulate_scroll)
        self.ids.status_label.text = "[color=aaaaaa]已停止[/color]"

    # -------------------------------
    # 4️⃣ 模拟滚动检测逻辑
    # -------------------------------
    def simulate_scroll(self, dt):
        if not self.scrolling:
            return False

        fake_page_text = random.choice([
            "NEWS", "HELLO", "ADJD", "DATA", "ANDROID", "TEXT", "AD-100"
        ])
        self.ids.log_area.text += f"\\n检测到内容: {fake_page_text}"

        if self.target_text in fake_page_text:
            self.ids.status_label.text = f"[color=00ff00]找到目标: {fake_page_text}![/color]"
            self.stop_search()
            return False


class AutoFinderApp(App):
    def build(self):
        self.title = "Auto Finder"
        return MainScreen()


if __name__ == "__main__":
    AutoFinderApp().run()
