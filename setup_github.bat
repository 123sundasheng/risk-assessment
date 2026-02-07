@echo off
echo ========================================
echo GitHub Repository Setup Script
echo ========================================
echo.

REM 请在执行此脚本前先在GitHub上创建名为 risk-assessment 的空仓库
echo 请确保您已在 GitHub 创建了名为 'risk-assessment' 的空仓库
echo.
set /p GITHUB_USERNAME="请输入您的 GitHub 用户名: "

echo.
echo 正在添加远程仓库...
git remote add origin https://github.com/%GITHUB_USERNAME%/risk-assessment.git

echo.
echo 正在重命名分支为 main...
git branch -M main

echo.
echo 正在推送代码到 GitHub...
git push -u origin main

echo.
echo ========================================
echo 完成！您的代码已推送到 GitHub
echo 仓库地址: https://github.com/%GITHUB_USERNAME%/risk-assessment
echo ========================================
pause
