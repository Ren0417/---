#!/usr/bin/env python3
"""
替滚侠 - 简化版本
专注于核心功能：键盘快捷键模拟滚轮
"""

import json
import time
import threading
from pathlib import Path

try:
    import keyboard
    import win32gui
    import win32con
    import win32api
except ImportError as e:
    print(f"缺少依赖库: {e}")
    print("请运行: pip install keyboard pywin32")
    exit(1)

class SimpleScrollMaster:
    """简化版替滚侠"""

    def __init__(self):
        self.config = self.load_config()
        self.running = False

    def load_config(self):
        """加载配置"""
        return {
            "hotkeys": {
                "scroll_up": "f1",
                "scroll_down": "f2",
                "multi_scroll_up": "alt+1",
                "multi_scroll_down": "alt+2"
            },
            "scrolling": {
                "single_step": 3,
                "multi_step": 9
            }
        }

    def scroll_window(self, direction, steps):
        """向当前窗口发送滚轮事件"""
        try:
            # 获取当前活动窗口
            hwnd = win32gui.GetForegroundWindow()
            if not hwnd:
                return

            # 获取窗口客户区大小
            rect = win32gui.GetClientRect(hwnd)
            if not rect:
                return

            # 计算窗口中心点
            center_x = (rect[2] - rect[0]) // 2
            center_y = (rect[3] - rect[1]) // 2

            # 转换为屏幕坐标
            point = win32gui.ClientToScreen(hwnd, (center_x, center_y))

            # 设置鼠标位置到窗口中心
            win32api.SetCursorPos(point)

            # 计算滚轮数据 (正数向下，负数向上)
            wheel_data = steps * 120 if direction == "down" else -steps * 120

            # 发送滚轮消息
            win32api.SendMessage(
                hwnd,
                win32con.WM_MOUSEWHEEL,
                win32api.MAKELONG(0, wheel_data),
                win32api.MAKELONG(point[0], point[1])
            )

            print(f"滚动: {direction} {steps}步")

        except Exception as e:
            print(f"滚动失败: {e}")

    def setup_hotkeys(self):
        """设置热键"""
        hotkeys = self.config.get("hotkeys", {})

        # 注册快捷键
        keyboard.add_hotkey(hotkeys.get("scroll_up", "f1"),
                          lambda: self.scroll_window("up", self.config["scrolling"]["single_step"]))

        keyboard.add_hotkey(hotkeys.get("scroll_down", "f2"),
                          lambda: self.scroll_window("down", self.config["scrolling"]["single_step"]))

        keyboard.add_hotkey(hotkeys.get("multi_scroll_up", "alt+1"),
                          lambda: self.scroll_window("up", self.config["scrolling"]["multi_step"]))

        keyboard.add_hotkey(hotkeys.get("multi_scroll_down", "alt+2"),
                          lambda: self.scroll_window("down", self.config["scrolling"]["multi_step"]))

    def start(self):
        """启动服务"""
        print("替滚侠 v0.1.0 - 简化版")
        print("=" * 40)
        print("功能: 键盘快捷键模拟鼠标滚轮")
        print()
        print("快捷键说明:")
        hotkeys = self.config.get("hotkeys", {})
        print(f"  向上滚动: {hotkeys.get('scroll_up', 'F1')}")
        print(f"  向下滚动: {hotkeys.get('scroll_down', 'F2')}")
        print(f"  多步向上: {hotkeys.get('multi_scroll_up', 'Alt+1')}")
        print(f"  多步向下: {hotkeys.get('multi_scroll_down', 'Alt+2')}")
        print()
        print("按 Ctrl+C 退出程序")
        print("正在启动...")

        try:
            self.setup_hotkeys()
            self.running = True
            print("✅ 替滚侠已启动! 可以开始使用快捷键了")

            # 保持程序运行
            while self.running:
                time.sleep(0.1)

        except KeyboardInterrupt:
            print("\n收到退出信号...")
        finally:
            self.stop()

    def stop(self):
        """停止服务"""
        print("正在停止替滚侠...")
        self.running = False
        keyboard.unhook_all()
        print("✅ 替滚侠已停止")

def main():
    """主函数"""
    scroll_master = SimpleScrollMaster()
    scroll_master.start()

if __name__ == "__main__":
    main()