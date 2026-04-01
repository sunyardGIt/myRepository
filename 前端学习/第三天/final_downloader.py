# 简单的视频分析工具
import os

# 打印当前目录
print("Current directory:", os.getcwd())

# 目标HTML文件路径
html_file = "e:\APP\github\myRepository\前端学习\第三天\1.html"
print("HTML file path:", html_file)

# 检查文件是否存在
if os.path.exists(html_file):
    print("File exists: YES")
    
    # 读取HTML文件
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    print("File content:", content)
else:
    print("File exists: NO")

print("Script completed.")
