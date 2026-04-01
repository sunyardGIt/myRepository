print("Testing basic Python functionality...")
print("Hello, World!")

# 检查文件是否存在
import os
file_path = r'e:\APP\github\myRepository\前端学习\第三天\1.html'
print(f"File exists: {os.path.exists(file_path)}")

# 读取文件内容
if os.path.exists(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    print(f"File content: {content[:100]}...")
else:
    print("File not found!")
