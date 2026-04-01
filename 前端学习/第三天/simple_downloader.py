import urllib.request
import re
import os
import sys

# 打印调试信息
print("Python version:", sys.version)
print("Current working directory:", os.getcwd())

# 目标HTML文件路径
html_file = r'e:\APP\github\myRepository\前端学习\第三天\1.html'
print(f"HTML file path: {html_file}")
print(f"HTML file exists: {os.path.exists(html_file)}")

# 读取HTML文件
if os.path.exists(html_file):
    with open(html_file, 'r', encoding='utf-8') as f:
        html_content = f.read()
    print(f"Read HTML content: {html_content[:200]}...")
else:
    print("File not found!")
    exit()

# 提取blob URL
blob_url_match = re.search(r'src="(blob:.*?)"', html_content)
if blob_url_match:
    blob_url = blob_url_match.group(1)
    print(f"Found blob URL: {blob_url}")
else:
    print("No blob URL found in the HTML file")
    exit()

# 从blob URL中提取域名和部分信息
domain_match = re.search(r'blob:(https?://[^/]+)', blob_url)
if domain_match:
    domain = domain_match.group(1)
    print(f"Domain: {domain}")
else:
    print("No domain found in blob URL")
    exit()

# 提取可能的视频ID
video_id_match = re.search(r'blob:https?://[^/]+/(.*)', blob_url)
if video_id_match:
    video_id = video_id_match.group(1)
    print(f"Possible video ID: {video_id}")
else:
    print("No video ID found in blob URL")

# 注意：由于blob URL是浏览器内存中的临时URL，直接下载是不可能的
# 这里只是演示如何提取信息
print("\nNote: Blob URLs are temporary URLs in browser memory and cannot be directly downloaded.")
print("To download the video, you would need to:")
print("1. Analyze the website's API to find the actual video source")
print("2. Use a browser automation tool to capture the video as it plays")
print("3. Or use network monitoring tools to find the video URL when the page loads")

# 保存提取的信息到文件
info_file = r'e:\APP\github\myRepository\前端学习\第三天\video_info.txt'
with open(info_file, 'w', encoding='utf-8') as f:
    f.write(f"Blob URL: {blob_url}\n")
    f.write(f"Domain: {domain}\n")
    if 'video_id' in locals():
        f.write(f"Video ID: {video_id}\n")
    f.write("\nNote: Blob URLs cannot be directly downloaded.\n")
    f.write("You need to find the actual video source URL.\n")

print(f"\nVideo information saved to: {info_file}")
print("Script completed.")
