import requests
import re
import json
import os
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# 目标小红书链接
url = "https://www.xiaohongshu.com/explore/693f5f99000000001e03442d?note_flow_source=wechat&xsec_token=CBVnlOOAymkPUiABX0zDalCFUhXOYGmpoyk1salf6SXAU="

# 配置Selenium
chrome_options = Options()
chrome_options.add_argument('--headless')  # 无头模式
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')

# 尝试通过Selenium获取真实视频源
def get_video_source():
    try:
        print("正在打开小红书页面...")
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)
        time.sleep(5)  # 等待页面加载
        
        # 提取页面中的视频源
        page_source = driver.page_source
        
        # 查找视频标签
        soup = BeautifulSoup(page_source, 'html.parser')
        video_tags = soup.find_all('video')
        print(f"找到 {len(video_tags)} 个视频标签")
        
        for video in video_tags:
            if video.get('src'):
                print(f"视频src: {video.get('src')}")
                # 如果不是blob URL，直接返回
                if not video.get('src').startswith('blob:'):
                    print("找到真实视频源")
                    driver.quit()
                    return video.get('src')
        
        # 查找可能的JSON数据
        print("正在查找JSON数据...")
        # 小红书的视频数据通常在JSON中
        json_matches = re.findall(r'window\.__INITIAL_STATE__\s*=\s*(.*?);\s*</script>', page_source, re.DOTALL)
        if json_matches:
            print("找到INITIAL_STATE JSON")
            try:
                data = json.loads(json_matches[0])
                # 这里需要根据小红书的实际JSON结构来提取视频URL
                # 不同版本的小红书可能有不同的结构
                print("JSON数据提取成功")
                # 保存JSON数据到文件以便分析
                with open('xiaohongshu_data.json', 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                print("JSON数据已保存到 xiaohongshu_data.json")
            except Exception as e:
                print(f"JSON解析错误: {e}")
        
        # 查找其他可能的视频源
        video_urls = re.findall(r'"video"\s*:\s*{[^}]*"url"\s*:\s*"([^"]+)"', page_source)
        if video_urls:
            print(f"找到 {len(video_urls)} 个可能的视频URL")
            for video_url in video_urls:
                print(f"视频URL: {video_url}")
                driver.quit()
                return video_url
        
        driver.quit()
        return None
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        return None

# 下载视频
def download_video(video_url, output_path):
    try:
        print(f"正在下载视频: {video_url}")
        response = requests.get(video_url, stream=True, timeout=60, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        downloaded_size = 0
        
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded_size += len(chunk)
                    if total_size > 0:
                        progress = (downloaded_size / total_size) * 100
                        print(f"下载进度: {progress:.2f}%", end='\r')
        
        print(f"\n视频下载成功: {output_path}")
        return True
    except Exception as e:
        print(f"下载错误: {e}")
        return False

if __name__ == "__main__":
    print("开始下载小红书视频...")
    print(f"目标URL: {url}")
    
    # 尝试获取视频源
    video_url = get_video_source()
    
    if video_url:
        # 定义输出路径
        output_dir = "e:\APP\github\myRepository\前端学习\第三天"
        output_file = os.path.join(output_dir, f"xiaohongshu_video_{int(time.time())}.mp4")
        print(f"输出文件: {output_file}")
        
        # 下载视频
        download_video(video_url, output_file)
    else:
        print("无法找到视频源")
        print("请尝试使用浏览器开发者工具的网络面板查找视频URL")
