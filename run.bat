@echo off
chcp 65001 >nul
title 替滚侠 - 启动脚本

echo.
echo ========================================
echo    替滚侠 - 键盘滚轮模拟工具
echo ========================================
echo.

echo 正在检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到 Python，请先安装 Python 3.7+
    pause
    exit /b 1
)

echo ✅ Python 环境正常

echo.
echo 正在安装依赖库...
python -m pip install keyboard pywin32 --quiet
if errorlevel 1 (
    echo ⚠️  依赖安装可能有问题，但尝试运行程序...
)

echo.
echo 正在启动替滚侠...
echo.
echo 快捷键说明:
echo   F1     - 向上滚动
echo   F2     - 向下滚动
echo   Alt+1  - 多步向上滚动
echo   Alt+2  - 多步向下滚动
echo.
echo 按 Ctrl+C 退出程序
echo.
echo ========================================

python simple_scroll.py

echo.
echo 程序已退出，按任意键关闭窗口...
pause >nul