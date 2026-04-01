# -*- coding: utf-8 -*-
import re
import os

# 目标HTML文件路径
html_file = r'e:\APP\github\myRepository\前端学习\第三天\1.html'

print("=== Blob URL 分析工具 ===")
print(f"分析文件: {html_file}")

# 读取HTML文件
if os.path.exists(html_file):
    with open(html_file, 'r', encoding='utf-8') as f:
        html_content = f.read()
    print("✓ 成功读取HTML文件")
else:
    print("✗ 文件不存在")
    exit()

# 提取blob URL
blob_url_match = re.search(r'src="(blob:.*?)"', html_content)
if blob_url_match:
    blob_url = blob_url_match.group(1)
    print(f"✓ 找到Blob URL: {blob_url}")
else:
    print("✗ 未找到Blob URL")
    exit()

# 从blob URL中提取域名和部分信息
domain_match = re.search(r'blob:(https?://[^/]+)', blob_url)
if domain_match:
    domain = domain_match.group(1)
    print(f"✓ 提取域名: {domain}")
else:
    print("✗ 未提取到域名")
    exit()

# 提取可能的视频ID
video_id_match = re.search(r'blob:https?://[^/]+/(.*)', blob_url)
if video_id_match:
    video_id = video_id_match.group(1)
    print(f"✓ 提取视频ID: {video_id}")
else:
    print("✗ 未提取到视频ID")

print("\n=== 下载说明 ===")
print("Blob URL是浏览器内存中的临时URL，不能直接下载。")
print("要下载此视频，您需要：")
print("1. 使用浏览器开发者工具的网络面板，找到实际的视频源URL")
print("2. 或者使用浏览器自动化工具（如Selenium）模拟访问并捕获视频")
print("3. 或者分析小红书的API，找到视频的真实地址")

# 保存提取的信息到文件
info_file = r'e:\APP\github\myRepository\前端学习\第三天\video_info.txt'
with open(info_file, 'w', encoding='utf-8') as f:
    f.write(f"Blob URL: {blob_url}\n")
    f.write(f"域名: {domain}\n")
    if 'video_id' in locals():
        f.write(f"视频ID: {video_id}\n")
    f.write("\n下载说明:\n")
    f.write("1. 使用浏览器开发者工具的网络面板，找到实际的视频源URL\n")
    f.write("2. 或者使用浏览器自动化工具（如Selenium）模拟访问并捕获视频\n")
    f.write("3. 或者分析小红书的API，找到视频的真实地址\n")

print(f"\n✓ 分析结果已保存到: {info_file}")
print("脚本执行完成。")
