# 简单的小红书视频下载脚本

$url = "https://www.xiaohongshu.com/explore/693f5f99000000001e03442d?note_flow_source=wechat&xsec_token=CBVnlOOAymkPUiABX0zDalCFUhXOYGmpoyk1salf6SXAU="
$outputFile = "xhs_page.html"

Write-Host "正在获取小红书页面内容..."

# 获取页面内容
try {
    $response = Invoke-WebRequest -Uri $url -UserAgent "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36" -TimeoutSec 30
    $content = $response.Content
    Write-Host "页面获取成功，状态码: $($response.StatusCode)"
    
    # 保存页面内容到文件
    $content | Out-File -FilePath $outputFile -Encoding UTF8
    Write-Host "页面内容已保存到 $outputFile"
    
    # 查找视频标签
    Write-Host "正在查找视频标签..."
    $videoTags = $content | Select-String -Pattern '<video[^>]*src="([^"]+)"[^>]*>' -AllMatches
    if ($videoTags.Matches) {
        Write-Host "找到 $($videoTags.Matches.Count) 个视频标签"
        foreach ($match in $videoTags.Matches) {
            Write-Host "视频src: $($match.Groups[1].Value)"
        }
    }
    
} catch {
    Write-Host "错误: $($_.Exception.Message)"
}

Write-Host "分析完成"
