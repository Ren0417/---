# 替滚侠 - 技术实现方案

## 1. 项目概述

### 1.1 项目简介
**替滚侠** 是一个基于 AutoHotkey 技术的 Windows 桌面应用程序，旨在为鼠标滚轮故障用户提供键盘快捷键滚动解决方案。

### 1.2 技术选择
- **主要技术**: AutoHotkey v2.0+ (最新稳定版)
- **开发语言**: AutoHotkey v2 Script
- **配置格式**: INI (兼容性好) / JSON (现代化选择)
- **编译工具**: AutoHotkey v2 自带编译器
- **目标平台**: Windows 10/11 (重点支持)，向下兼容 Windows 7/8
- **开发环境**: VS Code + AutoHotkey v2 Extension

### 1.3 核心优势
- **现代化语法**: AutoHotkey v2 提供更清晰、更直观的语法
- **面向对象**: 支持现代编程范式，代码结构更清晰
- **内置GUI**: v2版本内置强大的GUI框架，界面开发更简单
- **事件驱动**: 完善的事件处理机制，响应更及时
- **热键增强**: 更强大的热键系统，支持上下文感知
- **零依赖**: 编译后独立运行，无需运行时环境
- **轻量级**: 内存占用 <50MB，资源占用极低
- **快速迭代**: 4-6小时完成 MVP

## 2. 系统架构

### 2.1 文件结构
```
替滚侠/
├── src/                     # 源代码目录
│   ├── main.ahk            # 主程序入口
│   ├── config.ahk          # 配置管理模块
│   ├── hotkeys.ahk         # 热键处理模块
│   ├── scrolling.ahk       # 滚动模拟模块
│   └── gui.ahk             # 界面交互模块
├── config/                  # 配置文件目录
│   └── settings.ini        # 用户配置文件
├── assets/                  # 资源文件目录
│   └── icon.ico            # 托盘图标
├── build/                   # 构建输出目录
│   └── 替滚侠.exe           # 可执行文件
├── docs/                    # 文档目录
│   ├── mvp-prd.md          # 产品需求文档
│   └── technical-design.md # 技术设计文档
└── README.md               # 项目说明
```

### 2.2 模块架构
```
┌─────────────────┐
│   main.ahk      │ ← 程序入口、模块协调
├─────────────────┤
│   hotkeys.ahk   │ ← 热键监听、事件分发
├─────────────────┤
│ scrolling.ahk   │ ← 滚动模拟、窗口适配
├─────────────────┤
│   config.ahk    │ ← 配置管理、参数加载
├─────────────────┤
│     gui.ahk     │ ← 系统托盘、用户界面
└─────────────────┘
```

## 3. 核心功能实现

### 3.1 滚动模拟模块 (scrolling.ahk)

#### 3.1.1 基础滚动函数 (AutoHotkey v2 语法)
```autohotkey
; 向下滚动指定步数
ScrollDown(steps := 3) {
    global config
    if (!config.enabled) {
        return
    }

    ; 获取当前活动窗口
    active_window := WinGetID("A")

    ; 发送滚轮事件
    if (config.targetMode = "active") {
        Send("{WheelDown " steps "}")
    } else {
        ControlSend("{WheelDown " steps "}", , "ahk_id " active_window)
    }
}

; 向上滚动指定步数
ScrollUp(steps := 3) {
    global config
    if (!config.enabled) {
        return
    }

    active_window := WinGetID("A")

    if (config.targetMode = "active") {
        Send("{WheelUp " steps "}")
    } else {
        ControlSend("{WheelUp " steps "}", , "ahk_id " active_window)
    }
}
```

#### 3.1.2 应用程序适配 (AutoHotkey v2 语法)
```autohotkey
; 获取应用程序特定滚动配置
GetAppScrollConfig() {
    process_name := WinGetProcessName("A")
    window_class := WinGetClass("A")

    ; 检查是否在黑名单中
    if (IsInBlacklist(process_name)) {
        return {enabled: false}
    }

    ; 检查特殊应用配置
    switch process_name {
        case "chrome.exe":
            return {scrollStep: 5, scrollDelay: 30}
        case "notepad++.exe":
            return {scrollStep: 4, scrollDelay: 20}
        case "msedge.exe":
            return {scrollStep: 6, scrollDelay: 25}
        default:
            return {scrollStep: config.scrollStep, scrollDelay: config.scrollDelay}
    }
}
```

### 3.2 热键处理模块 (hotkeys.ahk)

#### 3.2.1 全局热键绑定 (AutoHotkey v2 语法)
```autohotkey
; 初始化热键
InitHotkeys() {
    global config

    ; 单步滚动热键
    Hotkey(config.scrollDownKey, (*) => ScrollDown(config.scrollStep))
    Hotkey(config.scrollUpKey, (*) => ScrollUp(config.scrollStep))

    ; 多步滚动热键
    Hotkey(config.multiScrollDownKey, (*) => ScrollDown(config.multiScrollStep))
    Hotkey(config.multiScrollUpKey, (*) => ScrollUp(config.multiScrollStep))

    ; 功能热键
    Hotkey(config.toggleKey, ToggleEnabled)
    Hotkey(config.settingsKey, ShowSettings)
}

; 上下文感知热键示例
#HotIf WinActive("ahk_class Notepad")
F1::MsgBox("在记事本中按下了F1")
#HotIf WinActive("ahk_class Chrome_WidgetWin_1")
F1::MsgBox("在Chrome中按下了F1")
#HotIf
F1::ScrollDown(3)  ; 默认滚动行为
```

#### 3.2.2 热键冲突检测 (AutoHotkey v2 语法)
```autohotkey
; 检查热键是否已被占用
CheckHotkeyConflict(hotkey) {
    try {
        Hotkey(hotkey, TestConflict)
        Hotkey(hotkey, "Off")
        return false  ; 无冲突
    } catch {
        return true  ; 冲突
    }
}

TestConflict() {
    ; 测试函数
}

; 动态热键注册示例
RegisterCustomHotkey(hotkeyString, callback) {
    if (CheckHotkeyConflict(hotkeyString)) {
        MsgBox("热键冲突: " hotkeyString " 已被其他程序占用")
        return false
    }

    Hotkey(hotkeyString, callback)
    return true
}
```

### 3.3 配置管理模块 (config.ahk)

#### 3.3.1 配置文件结构
```ini
[Settings]
enabled=1
scrollStep=3
multiScrollStep=9
scrollDelay=50
targetMode=active
autoStart=1

[Hotkeys]
scrollDownKey=F1
scrollUpKey=F2
multiScrollDownKey=!1
multiScrollUpKey=!2
toggleKey=!p
settingsKey=!s

[Blacklist]
process1=game.exe
process2=fullscreen_app.exe

[Applications]
chrome.exe_scrollStep=5
chrome.exe_scrollDelay=30
notepad++.exe_scrollStep=4
```

#### 3.3.2 配置读写函数 (AutoHotkey v2 语法)
```autohotkey
; 配置对象类 (v2 面向对象特性)
class ConfigManager {
    __New() {
        this.configFile := A_ScriptDir "\config\settings.ini"
        this.defaultConfig := {
            enabled: true,
            scrollStep: 3,
            multiScrollStep: 9,
            scrollDelay: 50,
            targetMode: "active",
            autoStart: true,
            scrollDownKey: "F1",
            scrollUpKey: "F2",
            multiScrollDownKey: "!1",
            multiScrollUpKey: "!2",
            toggleKey: "!p",
            settingsKey: "!s"
        }
    }

    ; 加载配置
    Load() {
        config := Map()

        ; 加载默认值
        for key, value in this.defaultConfig {
            config[key] := value
        }

        ; 从INI文件读取配置
        config.enabled := IniRead(this.configFile, "Settings", "enabled", "1") = "1"
        config.scrollStep := Integer(IniRead(this.configFile, "Settings", "scrollStep", "3"))
        config.multiScrollStep := Integer(IniRead(this.configFile, "Settings", "multiScrollStep", "9"))
        config.scrollDelay := Integer(IniRead(this.configFile, "Settings", "scrollDelay", "50"))

        config.scrollDownKey := IniRead(this.configFile, "Hotkeys", "scrollDownKey", "F1")
        config.scrollUpKey := IniRead(this.configFile, "Hotkeys", "scrollUpKey", "F2")
        config.multiScrollDownKey := IniRead(this.configFile, "Hotkeys", "multiScrollDownKey", "!1")
        config.multiScrollUpKey := IniRead(this.configFile, "Hotkeys", "multiScrollUpKey", "!2")

        return config
    }

    ; 保存配置
    Save(config) {
        IniWrite(config.enabled ? "1" : "0", this.configFile, "Settings", "enabled")
        IniWrite(config.scrollStep, this.configFile, "Settings", "scrollStep")
        IniWrite(config.multiScrollStep, this.configFile, "Settings", "multiScrollStep")
        IniWrite(config.scrollDelay, this.configFile, "Settings", "scrollDelay")

        IniWrite(config.scrollDownKey, this.configFile, "Hotkeys", "scrollDownKey")
        IniWrite(config.scrollUpKey, this.configFile, "Hotkeys", "scrollUpKey")
        IniWrite(config.multiScrollDownKey, this.configFile, "Hotkeys", "multiScrollDownKey")
        IniWrite(config.multiScrollUpKey, this.configFile, "Hotkeys", "multiScrollUpKey")
    }
}

; 使用示例
configManager := ConfigManager()
global config := configManager.Load()
```

### 3.4 界面交互模块 (gui.ahk)

#### 3.4.1 系统托盘集成 (AutoHotkey v2 语法)
```autohotkey
; 初始化系统托盘
InitTray() {
    global config

    ; 设置托盘图标
    A_TrayMenu.SetIcon("assets\icon.ico")

    ; 设置托盘提示
    UpdateTrayTip()

    ; 清除默认菜单项
    A_TrayMenu.Delete()

    ; 添加自定义托盘菜单
    A_TrayMenu.Add("启用滚动", ToggleEnabled)
    A_TrayMenu.Add("设置", ShowSettings)
    A_TrayMenu.Add()  ; 分隔线
    A_TrayMenu.Add("关于", ShowAbout)
    A_TrayMenu.Add("退出", ExitApp)

    ; 设置菜单状态
    UpdateTrayMenu()
}

; 更新托盘提示
UpdateTrayTip() {
    global config
    if (config.enabled) {
        A_TrayMenu.SetToolTip("替滚侠 - 已启用`nF1/F2: 单步滚动`nAlt+1/2: 多步滚动")
    } else {
        A_TrayMenu.SetToolTip("替滚侠 - 已禁用")
    }
}

; 更新托盘菜单状态
UpdateTrayMenu() {
    global config
    if (config.enabled) {
        A_TrayMenu.Uncheck("启用滚动")
    } else {
        A_TrayMenu.Check("启用滚动")
    }
}

; 事件处理函数
ToggleEnabled() {
    global config
    config.enabled := !config.enabled
    UpdateTrayMenu()
    UpdateTrayTip()
    configManager.Save(config)
}

ShowSettings() {
    CreateSettingsGUI()
}

ShowAbout() {
    MsgBox("替滚侠 v1.0`n`n一个简单易用的键盘滚动工具`n`n技术栈: AutoHotkey v2", "关于")
}
```

#### 3.4.2 设置界面 (AutoHotkey v2 现代化GUI)
```autohotkey
; 创建设置界面
CreateSettingsGUI() {
    global config, settingsGui

    ; 创建设置窗口
    settingsGui := Gui("+Resize", "替滚侠 - 设置")
    settingsGui.SetFont("s10")

    ; 滚动设置组
    settingsGui.Add("GroupBox", "x10 y10 w300 h120", "滚动设置")
    settingsGui.Add("Text", "x20 y30", "单步滚动步数:")
    scrollStepEdit := settingsGui.Add("Edit", "x120 y30 w50 vScrollStep", config.scrollStep)
    settingsGui.Add("Text", "x20 y60", "多步滚动步数:")
    multiScrollStepEdit := settingsGui.Add("Edit", "x120 y60 w50 vMultiScrollStep", config.multiScrollStep)
    settingsGui.Add("Text", "x20 y90", "滚动延迟 (ms):")
    scrollDelayEdit := settingsGui.Add("Edit", "x120 y90 w50 vScrollDelay", config.scrollDelay)

    ; 热键设置组
    settingsGui.Add("GroupBox", "x10 y140 w300 h100", "热键设置")
    settingsGui.Add("Text", "x20 y160", "向下滚动:")
    scrollDownKeyCtrl := settingsGui.Add("Hotkey", "x120 y160 w100 vScrollDownKey", config.scrollDownKey)
    settingsGui.Add("Text", "x20 y185", "向上滚动:")
    scrollUpKeyCtrl := settingsGui.Add("Hotkey", "x120 y185 w100 vScrollUpKey", config.scrollUpKey)

    ; 系统设置组
    settingsGui.Add("GroupBox", "x10 y250 w300 h80", "系统设置")
    autoStartCheck := settingsGui.Add("CheckBox", "x20 y270 vAutoStart", "开机自启动")
    enabledCheck := settingsGui.Add("CheckBox", "x20 y290 vEnabled", "启用滚动功能")

    ; 设置复选框状态
    autoStartCheck.Value := config.autoStart
    enabledCheck.Value := config.enabled

    ; 按钮组
    saveBtn := settingsGui.Add("Button", "Default x10 y340 w80 h30", "保存")
    resetBtn := settingsGui.Add("Button", "x100 y340 w80 h30", "重置")
    cancelBtn := settingsGui.Add("Button", "x190 y340 w80 h30", "取消")

    ; 绑定事件处理
    saveBtn.OnEvent("Click", SaveSettings)
    resetBtn.OnEvent("Click", ResetSettings)
    cancelBtn.OnEvent("Click", (*) => settingsGui.Close())
    settingsGui.OnEvent("Close", (*) => settingsGui.Destroy())
    settingsGui.OnEvent("Escape", (*) => settingsGui.Destroy())

    ; 显示窗口
    settingsGui.Show("w320 h380")
}

; 保存设置
SaveSettings(*) {
    global config, settingsGui, configManager

    ; 获取用户输入
    userConfig := settingsGui.Submit()

    ; 更新配置
    config.scrollStep := Integer(userConfig.ScrollStep)
    config.multiScrollStep := Integer(userConfig.MultiScrollStep)
    config.scrollDelay := Integer(userConfig.ScrollDelay)
    config.scrollDownKey := userConfig.ScrollDownKey
    config.scrollUpKey := userConfig.ScrollUpKey
    config.autoStart := userConfig.AutoStart
    config.enabled := userConfig.Enabled

    ; 保存到文件
    configManager.Save(config)

    ; 重新初始化热键
    InitHotkeys()

    ; 更新托盘状态
    UpdateTrayMenu()
    UpdateTrayTip()

    ; 关闭窗口
    settingsGui.Close()

    MsgBox("设置已保存！", "成功", "T1")  ; 1秒后自动关闭
}

; 重置设置
ResetSettings(*) {
    global settingsGui, configManager

    if (MsgBox("确定要重置所有设置吗？", "确认", "YN") = "Yes") {
        ; 重新加载默认配置
        global config := configManager.Load()

        ; 关闭并重新打开设置窗口
        settingsGui.Close()
        CreateSettingsGUI()
    }
}
```

## 4. 开发计划

### 4.1 Phase 1: 核心MVP (1-2天)

#### Day 1 - 基础功能 (4小时)
- [x] 创建项目文件结构
- [ ] 编写 main.ahk 主程序入口
- [ ] 实现核心滚动功能 (scrolling.ahk)
- [ ] 创建基础配置系统 (config.ahk)

#### Day 2 - 系统集成 (5小时)
- [ ] 添加热键处理模块 (hotkeys.ahk)
- [ ] 实现系统托盘集成 (gui.ahk)
- [ ] 创建基础设置界面
- [ ] 功能测试与优化

### 4.2 Phase 2: 功能增强 (2-3天)

#### Day 3-4 - 应用适配
- [ ] 应用程序检测与适配
- [ ] 黑名单功能实现
- [ ] 游戏模式支持
- [ ] 高级配置选项

#### Day 5 - 体验优化
- [ ] 界面美化与优化
- [ ] 错误处理机制
- [ ] 性能监控与优化
- [ ] 打包与分发

### 4.3 Phase 3: 完善与发布 (1天)

#### 最终优化
- [ ] 全面测试
- [ ] 文档编写
- [ ] 创建安装包
- [ ] 准备发布

## 5. 技术要点

### 5.1 关键技术实现

#### 5.1.1 滚动模拟技术
- **Send 命令**: 直接发送滚轮事件到前台窗口
- **ControlSend**: 精确发送到指定控件，提高兼容性
- **滚动步数控制**: 通过参数控制滚动距离

#### 5.1.2 热键监听技术
- **全局热键注册**: AutoHotkey 原生支持
- **组合键支持**: 支持修饰键 (Alt, Ctrl, Shift)
- **动态热键更新**: 运行时修改热键绑定

#### 5.1.3 窗口检测技术
- **活动窗口获取**: WinGet 命令获取当前窗口信息
- **进程名识别**: 判断目标应用程序
- **窗口类检测**: 精确识别窗口类型

### 5.2 性能优化

#### 5.2.1 内存管理
- **全局变量优化**: 合理使用全局和局部变量
- **定时器控制**: 避免不必要的定时检查
- **资源释放**: 及时释放不再使用的资源

#### 5.2.2 响应速度优化
- **事件驱动**: 基于事件的响应机制
- **异步处理**: 避免阻塞主线程
- **缓存机制**: 缓存常用配置信息

### 5.3 兼容性考虑

#### 5.3.1 应用程序兼容性
- **浏览器适配**: Chrome, Firefox, Edge 等
- **办公软件适配**: Office, WPS, Notepad++ 等
- **游戏适配**: 全屏游戏、窗口游戏等
- **特殊应用**: CAD 软件、图像处理软件等

#### 5.3.2 系统兼容性
- **Windows 版本**: 支持 Windows 7 到 Windows 11
- **权限要求**: 可能需要管理员权限
- **安全软件**: 兼容主流杀毒软件

## 6. 质量保证

### 6.1 测试策略

#### 6.1.1 功能测试
- **基础滚动测试**: 验证 F1/F2, Alt+1/2 功能
- **配置测试**: 验证配置保存/加载功能
- **界面测试**: 验证托盘菜单和设置界面

#### 6.1.2 兼容性测试
- **应用程序测试**: 在主流应用中测试滚动功能
- **系统测试**: 在不同 Windows 版本中测试
- **性能测试**: 监控内存占用和响应时间

#### 6.1.3 压力测试
- **长时间运行**: 测试 24 小时连续运行稳定性
- **高频使用**: 测试快速连续按键响应
- **多应用切换**: 测试应用切换时的滚动准确性

### 6.2 错误处理

#### 6.2.1 异常捕获
- **配置文件错误**: 处理配置文件损坏或缺失
- **热键冲突**: 检测并处理热键占用问题
- **系统权限**: 处理权限不足的情况

#### 6.2.2 用户友好提示
- **错误提示**: 清晰的错误信息显示
- **操作指导**: 提供解决方案指导
- **日志记录**: 记录关键操作和错误信息

## 7. 部署与分发

### 7.1 构建流程

#### 7.1.1 编译配置 (AutoHotkey v2)
```autohotkey
; 文件头 - v2 语法
#Requires AutoHotkey v2.0
#SingleInstance Force
#Warn All, StdOut
#Warn LocalSameAsGlobal, Off

; 持续运行
Persistent

; 设置工作目录
SetWorkingDir(A_ScriptDir)

; 编译器指令 (用于 .ahk 文件)
/*
@Ahk2Exe-ConsoleApp
@Ahk2Exe-Cont Title       替滚侠 - 编译输出
@Ahk2Exe-Base AutoHotkey32.exe    ; 或 AutoHotkey64.exe
@Ahk2Exe-UseResourcePack
@Ahk2Exe-SetCompanyName 替滚侠工作室
@Ahk2Exe-SetProductName 替滚侠
@Ahk2Exe-SetVersion 1.0.0.0
@Ahk2Exe-SetDescription 键盘滚动工具
@Ahk2Exe-SetCopyright Copyright (c) 2025
@Ahk2Exe-AddResource assets\icon.ico, 160
@Ahk2Exe-ExecutionLevel AdminRequested  ; 如需管理员权限
*/
```

#### 7.1.2 打包结构
```
Release/
├── 替滚侠.exe          # 主程序
├── config/
│   └── settings.ini   # 默认配置
├── README.txt         # 使用说明
└── uninstall.exe      # 卸载程序
```

### 7.2 分发策略

#### 7.2.1 绿色版
- **免安装**: 直接运行可执行文件
- **便携性**: 支持 U 盘等移动存储
- **配置分离**: 配置文件独立存放

#### 7.2.2 安装版
- **安装向导**: 提供安装路径选择
- **开机启动**: 可选的开机自启动
- **开始菜单**: 创建开始菜单快捷方式
- **卸载支持**: 完整的卸载程序

## 8. 未来扩展

### 8.1 功能扩展

#### 8.1.1 高级滚动
- **平滑滚动**: 实现渐变滚动效果
- **变速滚动**: 根据按键时长调整滚动速度
- **手势支持**: 支持鼠标手势触发滚动

#### 8.1.2 智能适配
- **AI 学习**: 学习用户使用习惯
- **场景识别**: 自动识别使用场景
- **动态调整**: 根据应用自动调整参数

### 8.2 技术升级

#### 8.2.1 架构升级
- **模块化重构**: 更好的模块化设计
- **插件系统**: 支持第三方插件扩展
- **云端同步**: 配置文件云端同步

#### 8.2.2 跨平台支持
- **macOS 支持**: 移植到 macOS 平台
- **Linux 支持**: 移植到 Linux 平台
- **Web 版本**: 开发浏览器扩展版本

---

## 9. AutoHotkey v2 现代化优势

### 9.1 语法改进
- **函数调用**: 统一使用函数语法 `WinGetID("A")` 替代 `WinGet, ID, A`
- **字符串处理**: 表达式语法 `Send("{WheelDown " steps "}")` 更直观
- **错误处理**: `try-catch` 机制更好的异常处理
- **类型系统**: 更强的类型检查和转换

### 9.2 面向对象编程
- **类定义**: 支持 `class` 关键字定义对象
- **Map 对象**: 现代化的键值对存储
- **事件驱动**: Lambda 函数和事件处理器
- **模块化**: 更好的代码组织结构

### 9.3 GUI 框架增强
- **面向对象GUI**: `Gui()` 对象创建和管理
- **事件处理**: `.OnEvent()` 方法绑定事件
- **控件类型**: 类型安全的控件创建
- **布局管理**: 更灵活的界面布局

### 9.4 热键系统升级
- **上下文感知**: `#HotIf` 支持条件热键
- **动态绑定**: 运行时热键注册和修改
- **冲突检测**: 更好的热键冲突处理
- **组合键**: 更强大的组合键支持

### 9.5 开发工具支持
- **VS Code 扩展**: 完整的语法高亮和调试支持
- **编译器增强**: `@Ahk2Exe-` 指令更强大
- **调试功能**: 内置调试和性能分析
- **代码提示**: 智能代码补全和错误检查

**文档版本**: 2.0
**创建日期**: 2025-10-28
**最后更新**: 2025-10-28
**文档状态**: AutoHotkey v2 技术设计阶段
**技术栈**: AutoHotkey v2.0+ (最新稳定版)