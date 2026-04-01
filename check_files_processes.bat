@echo off

:: 创建或清空结果文件
echo. > result.txt
echo 检查结果 > result.txt
echo =================== >> result.txt
echo 不存在的文件: >> result.txt

:: 检查文件是否存在
if not exist "e:\APP\github\myRepository\README.md" echo e:\APP\github\myRepository\README.md >> result.txt
if not exist "e:\APP\github\myRepository\jiaobe" echo e:\APP\github\myRepository\jiaobe >> result.txt
if not exist "e:\APP\github\myRepository\前端学习\第一天\blob_downloader.py" echo e:\APP\github\myRepository\前端学习\第一天\blob_downloader.py >> result.txt
if not exist "e:\APP\github\myRepository\前端学习\第二天\001-段落和标题.html" echo e:\APP\github\myRepository\前端学习\第二天\001-段落和标题.html >> result.txt
if not exist "e:\APP\github\myRepository\需求设计\生成项目阶段Excel.py" echo e:\APP\github\myRepository\需求设计\生成项目阶段Excel.py >> result.txt

echo. >> result.txt
echo 未运行的进程: >> result.txt

:: 检查进程是否运行
tasklist | find /i "chrome.exe" > nul
if errorlevel 1 echo chrome.exe >> result.txt

tasklist | find /i "notepad.exe" > nul
if errorlevel 1 echo notepad.exe >> result.txt

tasklist | find /i "python.exe" > nul
if errorlevel 1 echo python.exe >> result.txt

tasklist | find /i "cmd.exe" > nul
if errorlevel 1 echo cmd.exe >> result.txt

tasklist | find /i "explorer.exe" > nul
if errorlevel 1 echo explorer.exe >> result.txt

echo. >> result.txt
echo 检查完成 >> result.txt

:: 显示结果
type result.txt

echo.  
echo 检查已完成，结果已保存到 result.txt 文件中
pause