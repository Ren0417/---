#!/usr/bin/env python3
"""
替滚侠 - 可执行文件打包脚本
使用 PyInstaller 将 Python 程序打包为独立的 Windows 可执行文件
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def install_dependencies():
    """安装 PyInstaller"""
    print("正在安装 PyInstaller...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✅ PyInstaller 安装成功")
    except subprocess.CalledProcessError:
        print("❌ PyInstaller 安装失败")
        return False
    return True

def create_icon():
    """创建程序图标文件（如果不存在）"""
    icon_path = Path("icon.ico")
    if not icon_path.exists():
        print("⚠️  未找到 icon.ico 文件，将使用默认图标")
        return None
    return str(icon_path)

def build_executable():
    """构建可执行文件"""
    print("正在构建可执行文件...")

    # 清理之前的构建
    for path in ["build", "dist"]:
        if Path(path).exists():
            shutil.rmtree(path)

    # 构建参数
    cmd = [
        "pyinstaller",
        "--onefile",           # 打包为单个文件
        "--windowed",          # Windows下隐藏控制台窗口
        "--name=替滚侠",       # 可执行文件名
        "--clean",             # 清理临时文件
        "--add-data=config.json;.",  # 包含配置文件
        "main.py"              # 主程序文件
    ]

    # 如果有图标文件，添加图标参数
    icon_path = create_icon()
    if icon_path:
        cmd.insert(-1, f"--icon={icon_path}")

    try:
        subprocess.check_call(cmd)
        print("✅ 可执行文件构建成功")
        print(f"📁 输出目录: {Path('dist').absolute()}")

        # 检查输出文件
        exe_path = Path("dist") / "替滚侠.exe"
        if exe_path.exists():
            file_size = exe_path.stat().st_size / (1024 * 1024)  # MB
            print(f"📦 文件大小: {file_size:.1f} MB")
            print(f"🎯 可执行文件: {exe_path.absolute()}")

        return True

    except subprocess.CalledProcessError as e:
        print(f"❌ 构建失败: {e}")
        return False

def create_portable_package():
    """创建便携版本包"""
    dist_path = Path("dist")
    if not dist_path.exists():
        print("❌ 未找到构建输出目录")
        return

    portable_dir = Path("替滚侠-便携版")
    if portable_dir.exists():
        shutil.rmtree(portable_dir)

    portable_dir.mkdir()

    # 复制可执行文件
    exe_path = dist_path / "替滚侠.exe"
    if exe_path.exists():
        shutil.copy2(exe_path, portable_dir / "替滚侠.exe")

    # 复制必要文件
    files_to_copy = [
        "config.json",
        "README.md",
        "requirements.txt"
    ]

    for file_name in files_to_copy:
        src = Path(file_name)
        if src.exists():
            shutil.copy2(src, portable_dir / file_name)

    # 创建启动脚本
    bat_content = '''@echo off
title 替滚侠 - 键盘滚轮工具
echo 启动替滚侠...
start "" "替滚侠.exe"
timeout /t 2 /nobreak > nul
echo 替滚侠已在后台运行
echo 可在系统托盘中找到图标
pause
'''

    with open(portable_dir / "启动替滚侠.bat", "w", encoding="gbk") as f:
        f.write(bat_content)

    print(f"✅ 便携版创建完成: {portable_dir.absolute()}")

def main():
    """主函数"""
    print("替滚侠 - 可执行文件打包工具")
    print("=" * 50)

    # 检查当前目录
    if not Path("main.py").exists():
        print("❌ 未找到 main.py 文件，请在项目根目录运行此脚本")
        return

    # 安装依赖
    if not install_dependencies():
        return

    # 构建可执行文件
    if build_executable():
        # 创建便携版本
        create_portable_package()

        print("\n🎉 打包完成!")
        print("📁 输出目录结构:")
        print("   dist/替滚侠.exe           - 可执行文件")
        print("   替滚侠-便携版/            - 便携版本目录")
        print("   ├── 替滚侠.exe")
        print("   ├── config.json")
        print("   ├── README.md")
        print("   └── 启动替滚侠.bat")

    else:
        print("❌ 打包失败")

if __name__ == "__main__":
    main()