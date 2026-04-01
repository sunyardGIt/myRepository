@echo off
setlocal

set "URL=https://www.xiaohongshu.com/explore/693f5f99000000001e03442d?note_flow_source=wechat&xsec_token=CBVnlOOAymkPUiABX0zDalCFUhXOYGmpoyk1salf6SXAU="
set "OUTPUT=xiaohongshu_page.html"
set "VIDEO_OUTPUT=video.mp4"

echo 正在获取小红书页面内容...
curl -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36" -o "%OUTPUT%" "%URL%"

echo 页面内容已保存到 %OUTPUT%
echo 正在分析页面内容...

:: 这里可以添加分析HTML文件的命令
:: 由于批处理的局限性，我们可以手动分析HTML文件

echo 请使用文本编辑器打开 %OUTPUT% 文件，查找包含 video 标签的部分

echo 或者使用浏览器开发者工具的网络面板，找到实际的视频源URL

echo 然后使用以下命令下载视频：
echo curl -o "%VIDEO_OUTPUT%" "[视频URL]"

pause
endlocal
