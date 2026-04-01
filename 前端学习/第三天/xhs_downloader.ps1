# 小红书视频下载脚本

$url = "https://www.xiaohongshu.com/explore/693f5f99000000001e03442d?note_flow_source=wechat&xsec_token=CBVnlOOAymkPUiABX0zDalCFUhXOYGmpoyk1salf6SXAU="
$outputFile = "xhs_page.html"
$videoOutput = "xhs_video.mp4"

Write-Host "正在获取小红书页面内容..."

# 设置请求头
$headers = @{
    "User-Agent" = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    "Accept" = "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
    "Accept-Language" = "zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3"
    "Connection" = "keep-alive"
    "Referer" = "https://www.xiaohongshu.com/"
}

# 获取页面内容
try {
    $response = Invoke-WebRequest -Uri $url -Headers $headers -TimeoutSec 30
    $content = $response.Content
    Write-Host "页面获取成功，状态码: $($response.StatusCode)"
    
    # 保存页面内容到文件
    $content | Out-File -FilePath $outputFile -Encoding UTF8
    Write-Host "页面内容已保存到 $outputFile"
    
    # 查找视频标签
    Write-Host "正在查找视频标签..."
    $videoTags = Select-String -InputObject $content -Pattern '<video[^>]*src="([^"]+)"[^>]*>' -AllMatches
    if ($videoTags.Matches) {
        Write-Host "找到 $($videoTags.Matches.Count) 个视频标签"
        foreach ($match in $videoTags.Matches) {
            Write-Host "视频src: $($match.Groups[1].Value)"
        }
    }
    
    # 查找可能的JSON数据
    Write-Host "正在查找JSON数据..."
    $jsonMatches = Select-String -InputObject $content -Pattern 'window\.__INITIAL_STATE__\s*=\s*(.*?);\s*</script>' -AllMatches
    if ($jsonMatches.Matches) {
        Write-Host "找到INITIAL_STATE JSON"
        try {
            $jsonContent = $jsonMatches.Matches[0].Groups[1].Value
            # 保存JSON数据到文件
            $jsonContent | Out-File -FilePath "xhs_data.json" -Encoding UTF8
            Write-Host "JSON数据已保存到 xhs_data.json"
        } catch {
            Write-Host "JSON处理错误: $($_.Exception.Message)"
        }
    }
    
    # 查找其他可能的视频源
    Write-Host "正在查找其他视频源..."
    $videoUrls = Select-String -InputObject $content -Pattern '"video"\s*:\s*{[^}]*"url"\s*:\s*"([^"]+)"' -AllMatches
    if ($videoUrls.Matches) {
        Write-Host "找到 $($videoUrls.Matches.Count) 个可能的视频URL"
        foreach ($match in $videoUrls.Matches) {
            $videoUrl = $match.Groups[1].Value
            Write-Host "视频URL: $videoUrl"
            
            # 下载视频
            Write-Host "正在下载视频..."
            try {
                Invoke-WebRequest -Uri $videoUrl -Headers $headers -OutFile $videoOutput
                Write-Host "视频下载成功: $videoOutput"
                break
            } catch {
                Write-Host "下载错误: $($_.Exception.Message)"
            }
        }
    }
    
    # 查找m3u8格式的视频
    Write-Host "正在查找m3u8格式的视频..."
    $m3u8Urls = Select-String -InputObject $content -Pattern '"([^"]+\.m3u8[^"]*)"' -AllMatches
    if ($m3u8Urls.Matches) {
        Write-Host "找到 $($m3u8Urls.Matches.Count) 个m3u8视频URL"
        foreach ($match in $m3u8Urls.Matches) {
            Write-Host "m3u8 URL: $($match.Groups[1].Value)"
        }
    }
    
} catch {
    Write-Host "错误: $($_.Exception.Message)"
}

Write-Host "分析完成"
