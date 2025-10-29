#!/usr/bin/env python3
"""
替滚侠 - Windows键盘鼠标滚轮模拟工具
用键盘快捷键替代鼠标滚轮功能

作者: Claude Code
版本: 0.1.0 MVP
"""

import json
import time
import threading
import logging
from pathlib import Path
from typing import Dict, Any, Optional

import pywin32_system
from pynput import keyboard, mouse
import pystray
from PIL import Image
import win32gui
import win32con
import win32api

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scroll_master.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ScrollMaster:
    """替滚侠主类"""

    def __init__(self):
        self.config_path = Path(__file__).parent / "config.json"
        self.config = self.load_config()
        self.running = False
        self.listener = None
        self.icon = None

        # 默认设置
        self.scroll_delay = self.config.get("scrolling", {}).get("scroll_delay", 50)
        self.single_step = self.config.get("scrolling", {}).get("single_step", 3)
        self.multi_step = self.config.get("scrolling", {}).get("multi_step", 9)

    def load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        try:
            if self.config_path.exists():
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                logger.warning("配置文件不存在，使用默认配置")
                return self.get_default_config()
        except Exception as e:
            logger.error(f"加载配置文件失败: {e}")
            return self.get_default_config()

    def get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "hotkeys": {
                "scroll_up": "f1",
                "scroll_down": "f2",
                "multi_scroll_up": "alt+1",
                "multi_scroll_down": "alt+2"
            },
            "scrolling": {
                "single_step": 3,
                "multi_step": 9,
                "scroll_delay": 50
            },
            "applications": {
                "blacklist": [],
                "custom_settings": {}
            },
            "ui": {
                "show_notifications": True,
                "minimize_to_tray": True
            }
        }

    def save_config(self):
        """保存配置文件"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            logger.info("配置文件已保存")
        except Exception as e:
            logger.error(f"保存配置文件失败: {e}")

    def get_active_window(self) -> Optional[int]:
        """获取当前活动窗口句柄"""
        try:
            return win32gui.GetForegroundWindow()
        except Exception as e:
            logger.error(f"获取活动窗口失败: {e}")
            return None

    def scroll_window(self, direction: str, steps: int):
        """向指定窗口发送滚轮事件"""
        try:
            hwnd = self.get_active_window()
            if not hwnd:
                return

            # 获取窗口客户区域
            rect = win32gui.GetClientRect(hwnd)
            if rect:
                # 计算窗口中心点
                center_x = (rect[2] - rect[0]) // 2
                center_y = (rect[3] - rect[1]) // 2

                # 转换为屏幕坐标
                point = win32gui.ClientToScreen(hwnd, (center_x, center_y))

                # 设置鼠标位置
                win32api.SetCursorPos(point)

                # 发送滚轮事件
                wheel_data = -steps * 120 if direction == "up" else steps * 120
                win32api.SendMessage(
                    hwnd,
                    win32con.WM_MOUSEWHEEL,
                    win32api.MAKELONG(0, wheel_data),
                    win32api.MAKELONG(point[0], point[1])
                )

                logger.info(f"向窗口 {hwnd} 发送滚轮事件: {direction} {steps}步")
        except Exception as e:
            logger.error(f"发送滚轮事件失败: {e}")

    def on_key_press(self, key):
        """键盘按下事件处理"""
        try:
            # 转换按键为可读格式
            key_str = self.key_to_string(key)

            # 检查快捷键
            hotkeys = self.config.get("hotkeys", {})

            if key_str == hotkeys.get("scroll_up", "f1"):
                self.scroll_window("up", self.single_step)

            elif key_str == hotkeys.get("scroll_down", "f2"):
                self.scroll_window("down", self.single_step)

            elif key_str == hotkeys.get("multi_scroll_up", "alt+1"):
                self.scroll_window("up", self.multi_step)

            elif key_str == hotkeys.get("multi_scroll_down", "alt+2"):
                self.scroll_window("down", self.multi_step)

        except Exception as e:
            logger.error(f"按键处理失败: {e}")

    def key_to_string(self, key) -> str:
        """将按键对象转换为字符串"""
        try:
            if hasattr(key, 'char') and key.char:
                return key.char.lower()
            elif hasattr(key, 'name'):
                return key.name.lower()
            else:
                return str(key).lower()
        except:
            return str(key).lower()

    def create_icon(self) -> Image.Image:
        """创建系统托盘图标"""
        # 创建一个简单的图标
        icon_size = 64
        image = Image.new('RGB', (icon_size, icon_size), color='darkblue')

        # 绘制简单的滚轮图标
        from PIL import ImageDraw
        draw = ImageDraw.Draw(image)

        # 绘制一个滚轮形状
        draw.ellipse([16, 20, 48, 44], fill='white', outline='black')
        draw.line([32, 24, 32, 40], fill='black', width=2)
        draw.line([28, 28, 36, 28], fill='black', width=1)
        draw.line([28, 36, 36, 36], fill='black', width=1)

        return image

    def on_icon_click(self, icon, item):
        """托盘图标点击事件"""
        if str(item) == "退出":
            self.stop()

    def start_system_tray(self):
        """启动系统托盘"""
        try:
            # 创建托盘菜单
            menu = pystray.Menu(
                pystray.MenuItem("替滚侠 - 运行中", lambda: None),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("退出", self.on_icon_click)
            )

            # 创建并显示图标
            self.icon = pystray.Icon(
                "scroll_master",
                self.create_icon(),
                "替滚侠 - 键盘滚轮工具",
                menu
            )

            # 在单独线程中运行托盘
            threading.Thread(target=self.icon.run, daemon=True).start()
            logger.info("系统托盘已启动")

        except Exception as e:
            logger.error(f"启动系统托盘失败: {e}")

    def start(self):
        """启动替滚侠"""
        try:
            if self.running:
                logger.warning("替滚侠已在运行中")
                return

            logger.info("正在启动替滚侠...")

            # 启动系统托盘
            if self.config.get("ui", {}).get("minimize_to_tray", True):
                self.start_system_tray()

            # 启动键盘监听
            self.listener = keyboard.Listener(on_press=self.on_key_press)
            self.listener.start()

            self.running = True
            logger.info("替滚侠启动成功!")
            logger.info("快捷键设置:")
            hotkeys = self.config.get("hotkeys", {})
            logger.info(f"  向上滚动: {hotkeys.get('scroll_up', 'F1')}")
            logger.info(f"  向下滚动: {hotkeys.get('scroll_down', 'F2')}")
            logger.info(f"  多步向上: {hotkeys.get('multi_scroll_up', 'Alt+1')}")
            logger.info(f"  多步向下: {hotkeys.get('multi_scroll_down', 'Alt+2')}")

        except Exception as e:
            logger.error(f"启动失败: {e}")
            self.stop()

    def stop(self):
        """停止替滚侠"""
        try:
            logger.info("正在停止替滚侠...")

            self.running = False

            if self.listener:
                self.listener.stop()
                self.listener = None

            if self.icon:
                self.icon.stop()
                self.icon = None

            logger.info("替滚侠已停止")

        except Exception as e:
            logger.error(f"停止失败: {e}")


def main():
    """主函数"""
    print("替滚侠 v0.1.0 - 键盘鼠标滚轮模拟工具")
    print("=" * 50)

    scroll_master = ScrollMaster()

    try:
        # 启动应用
        scroll_master.start()

        # 保持程序运行
        while scroll_master.running:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n收到停止信号...")
    except Exception as e:
        print(f"程序异常: {e}")
    finally:
        scroll_master.stop()


if __name__ == "__main__":
    main()