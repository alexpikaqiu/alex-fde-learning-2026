@echo off
REM ====================================================
REM  Git Bash 启动器 - FDE 学习工作区
REM  双击运行：先打开 Git Bash 窗口（独立黑窗口）
REM ====================================================

REM 1. 先切换到 FDE 工作区
cd /d "D:\Alex.zhao\fde工程师（前沿部署工程师）\workbuddy文件\Claw"

REM 2. 直接启动 Git Bash（不通过 start，独立窗口）
REM    --cd=. 表示在当前 bat 的工作目录里打开
"C:\Users\WS\.workbuddy\vendor\PortableGit\git-bash.exe" --cd=.
