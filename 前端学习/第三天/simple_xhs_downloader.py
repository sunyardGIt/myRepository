import requests
import re
import json
import os

# 目标小红书链接
url = "https://www.xiaohongshu.com/explore/693f5f99000000001e03442d?note_flow_source=wechat&xsec_token=CBVnlOOAymkPUiABX0zDalCFUhXOYGmpoyk1salf6SXAU="

# 请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
    'Connection': 'keep-alive'
}

print("正在获取小红书页面内容...")
try:
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    page_content = response.text
    print("页面获取成功")
    
    # 保存页面内容到文件
    with open('xiaohongshu_page.html', 'w', encoding='utf-8') as f:
        f.write(page_content)
    print("页面内容已保存到 xiaohongshu_page.html")
    
    # 查找视频标签
    print("正在查找视频标签...")
    video_tags = re.findall(r'<video[^>]*src="([^"]+)"[^>]*>', page_content)
    if video_tags:
        print(f"找到 {len(video_tags)} 个视频标签")
        for tag in video_tags:
            print(f"视频src: {tag}")
    else:
        print("未找到视频标签")
    
    # 查找可能的JSON数据
    print("正在查找JSON数据...")
    json_matches = re.findall(r'window\.__INITIAL_STATE__\s*=\s*(.*?);\s*</script>', page_content, re.DOTALL)
    if json_matches:
        print("找到INITIAL_STATE JSON")
        try:
            data = json.loads(json_matches[0])
            print("JSON数据提取成功")
            # 保存JSON数据到文件
            with open('xiaohongshu_data.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("JSON数据已保存到 xiaohongshu_data.json")
        except Exception as e:
            print(f"JSON解析错误: {e}")
    else:
        print("未找到INITIAL_STATE JSON")
    
    # 查找其他可能的视频源
    print("正在查找其他视频源...")
    video_urls = re.findall(r'"video"\s*:\s*{[^}]*"url"\s*:\s*"([^"]+)"', page_content)
    if video_urls:
        print(f"找到 {len(video_urls)} 个可能的视频URL")
        for video_url in video_urls:
            print(f"视频URL: {video_url}")
    else:
        print("未找到其他视频源")
        
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()

print("分析完成")
