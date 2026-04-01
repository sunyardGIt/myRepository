import requests
import re
import json
import os
import time

# 目标小红书链接
url = "https://www.xiaohongshu.com/explore/693f5f99000000001e03442d?note_flow_source=wechat&xsec_token=CBVnlOOAymkPUiABX0zDalCFUhXOYGmpoyk1salf6SXAU="

# 请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
    'Connection': 'keep-alive',
    'Referer': 'https://www.xiaohongshu.com/'
}

def get_page_content():
    """获取页面内容"""
    print("正在获取小红书页面内容...")
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        print(f"页面获取成功，状态码: {response.status_code}")
        return response.text
    except Exception as e:
        print(f"获取页面失败: {e}")
        return None

def find_video_url(page_content):
    """查找视频URL"""
    if not page_content:
        return None
    
    # 保存页面内容到文件以便分析
    with open('xhs_page.html', 'w', encoding='utf-8') as f:
        f.write(page_content)
    print("页面内容已保存到 xhs_page.html")
    
    # 查找视频标签
    print("正在查找视频标签...")
    video_tags = re.findall(r'<video[^>]*src="([^"]+)"[^>]*>', page_content)
    if video_tags:
        print(f"找到 {len(video_tags)} 个视频标签")
        for tag in video_tags:
            print(f"视频src: {tag}")
    
    # 查找可能的JSON数据
    print("正在查找JSON数据...")
    # 小红书的视频数据通常在JSON中
    json_matches = re.findall(r'window\.__INITIAL_STATE__\s*=\s*(.*?);\s*</script>', page_content, re.DOTALL)
    if json_matches:
        print("找到INITIAL_STATE JSON")
        try:
            data = json.loads(json_matches[0])
            print("JSON数据提取成功")
            # 保存JSON数据到文件
            with open('xhs_data.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("JSON数据已保存到 xhs_data.json")
            # 尝试从JSON中提取视频URL
            if 'note' in data:
                note_data = data['note']
                if isinstance(note_data, dict):
                    for key, value in note_data.items():
                        if isinstance(value, dict) and 'video' in value:
                            video_info = value['video']
                            if 'url' in video_info:
                                print(f"从JSON中找到视频URL: {video_info['url']}")
                                return video_info['url']
        except Exception as e:
            print(f"JSON解析错误: {e}")
    
    # 查找其他可能的视频源
    print("正在查找其他视频源...")
    video_urls = re.findall(r'"video"\s*:\s*{[^}]*"url"\s*:\s*"([^"]+)"', page_content)
    if video_urls:
        print(f"找到 {len(video_urls)} 个可能的视频URL")
        for video_url in video_urls:
            print(f"视频URL: {video_url}")
            return video_url
    
    # 查找m3u8格式的视频
    m3u8_urls = re.findall(r'"([^"]+\.m3u8[^"]*)"', page_content)
    if m3u8_urls:
        print(f"找到 {len(m3u8_urls)} 个m3u8视频URL")
        for m3u8_url in m3u8_urls:
            print(f"m3u8 URL: {m3u8_url}")
            return m3u8_url
    
    return None

def download_video(video_url, output_path):
    """下载视频"""
    if not video_url:
        print("没有找到视频URL")
        return False
    
    print(f"正在下载视频: {video_url}")
    try:
        response = requests.get(video_url, headers=headers, stream=True, timeout=60)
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
    
    # 获取页面内容
    page_content = get_page_content()
    
    # 查找视频URL
    video_url = find_video_url(page_content)
    
    # 下载视频
    if video_url:
        output_dir = "e:\APP\github\myRepository\前端学习\第三天"
        output_file = os.path.join(output_dir, f"xhs_video_{int(time.time())}.mp4")
        print(f"输出文件: {output_file}")
        download_video(video_url, output_file)
    else:
        print("无法找到视频源")
        print("请尝试使用浏览器开发者工具的网络面板查找视频URL")
