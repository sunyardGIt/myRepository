import requests
import re
import json
import os
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

# 目标HTML文件路径
html_file = r'e:\APP\github\myRepository\前端学习\第三天\1.html'

# 读取HTML文件
with open(html_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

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

# 配置Selenium
chrome_options = Options()
chrome_options.add_argument('--headless')  # 无头模式
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--no-sandbox')

# 尝试通过Selenium获取真实视频源
def get_video_source():
    try:
        driver = webdriver.Chrome(options=chrome_options)
        # 注意：这里需要替换为实际的小红书视频页面URL
        # 由于我们只有一个HTML文件，这里使用一个示例URL
        sample_url = "https://www.xiaohongshu.com"
        driver.get(sample_url)
        time.sleep(3)  # 等待页面加载
        
        # 提取页面中的视频源
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')
        
        # 查找视频标签
        video_tags = soup.find_all('video')
        print(f"Found {len(video_tags)} video tags")
        
        for video in video_tags:
            if video.get('src') and not video.get('src').startswith('blob:'):
                print(f"Found video source: {video.get('src')}")
                return video.get('src')
        
        # 查找可能的JSON数据
        json_matches = re.findall(r'\{[^}]*"video"[^}]*\}', page_source)
        print(f"Found {len(json_matches)} possible video JSON objects")
        
        for match in json_matches:
            try:
                data = json.loads(match)
                if 'video' in data and 'url' in data['video']:
                    print(f"Found video URL in JSON: {data['video']['url']}")
                    return data['video']['url']
            except:
                pass
        
        driver.quit()
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

# 下载视频
def download_video(video_url, output_path):
    try:
        print(f"Downloading video from: {video_url}")
        response = requests.get(video_url, stream=True, timeout=30)
        response.raise_for_status()
        
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        
        print(f"Video downloaded successfully: {output_path}")
        return True
    except Exception as e:
        print(f"Download error: {e}")
        return False

if __name__ == "__main__":
    try:
        print("Starting video download process...")
        print(f"HTML file path: {html_file}")
        print(f"HTML file exists: {os.path.exists(html_file)}")
        
        # 尝试获取视频源
        video_url = get_video_source()
        
        if video_url:
            # 定义输出路径
            output_dir = os.path.dirname(html_file)
            output_file = os.path.join(output_dir, f"video_{int(time.time())}.mp4")
            print(f"Output file: {output_file}")
            
            # 下载视频
            download_video(video_url, output_file)
        else:
            print("Could not find video source. Trying alternative methods...")
            
            # 备选方案：直接使用HTML中的信息构建可能的视频URL
            # 注意：这只是一个尝试，实际的小红书API可能不同
            possible_url = f"{domain}/api/some/video/endpoint?id={video_id}" if 'video_id' in locals() else domain
            print(f"Trying possible URL: {possible_url}")
            
            # 定义输出路径
            output_dir = os.path.dirname(html_file)
            output_file = os.path.join(output_dir, f"video_{int(time.time())}.mp4")
            print(f"Output file: {output_file}")
            
            # 尝试下载
            download_video(possible_url, output_file)
    except Exception as e:
        print(f"Main error: {e}")
        import traceback
        traceback.print_exc()
