# 替滚侠 - Windows键盘滚轮模拟工具

一款用键盘快捷键替代鼠标滚轮功能的Windows桌面工具，适用于鼠标滚轮损坏或希望使用键盘高效滚动的用户。

## 功能特性

- ✅ **基础滚动**: F1向下、F2向上单步滚动
- ✅ **多步滚动**: Alt+1向下3步、Alt+2向上3步
- ✅ **后台运行**: 系统托盘常驻，不影响其他操作
- ✅ **全局热键**: 支持在任何应用中使用
- ✅ **高度兼容**: 支持办公软件、浏览器、游戏等
- ✅ **自定义配置**: JSON配置文件，支持修改快捷键和滚动参数

## 安装使用

### 1. 安装Python依赖

```bash
pip install -r requirements.txt
```

### 2. 运行程序

```bash
python main.py
```

程序启动后会显示在系统托盘中，可以开始使用快捷键进行滚动。

### 3. 默认快捷键

| 功能 | 快捷键 | 说明 |
|------|--------|------|
| 向上滚动 | F1 | 单步向上滚动3格 |
| 向下滚动 | F2 | 单步向下滚动3格 |
| 多步向上 | Alt+1 | 一次性向上滚动9格 |
| 多步向下 | Alt+2 | 一次性向下滚动9格 |

## 配置说明

配置文件 `config.json` 位于程序目录下，可以自定义以下设置：

```json
{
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
    "show_notifications": true,
    "minimize_to_tray": true
  }
}
```

### 配置项说明

- **hotkeys**: 自定义快捷键映射
- **scrolling**: 滚动参数设置
  - `single_step`: 单步滚动的格数
  - `multi_step`: 多步滚动的格数
  - `scroll_delay`: 滚动间隔（毫秒）
- **applications**: 应用程序黑名单和特殊设置
- **ui**: 界面相关设置

## 系统要求

- Windows 10/11
- Python 3.7+
- 管理员权限（某些游戏可能需要）

## 常见问题

### Q: 在游戏中不生效？
A: 某些游戏有输入保护机制，请尝试以管理员身份运行程序。

### Q: 如何修改快捷键？
A: 编辑 `config.json` 文件中的 `hotkeys` 部分，然后重启程序。

### Q: 程序占用资源多吗？
A: 程序在后台运行时内存占用小于20MB，CPU占用几乎为0。

### Q: 如何完全退出程序？
A: 右键点击系统托盘图标，选择"退出"。

## 开发说明

本项目使用以下技术栈：

- **Python 3.7+**: 主程序语言
- **pynput**: 全局键盘监听
- **pywin32**: Windows API调用
- **pystray**: 系统托盘集成
- **Pillow**: 图标生成

### 项目结构

```
替滚侠/
├── main.py              # 主程序
├── config.json          # 配置文件
├── requirements.txt     # Python依赖
├── README.md           # 说明文档
└── docs/               # 开发文档
    └── mvp-prd.md      # 产品需求文档
```

## 许可证

本项目仅供学习和个人使用。

## 贡献

欢迎提交Issue和Pull Request来改进这个工具。