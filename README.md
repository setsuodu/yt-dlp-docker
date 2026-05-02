# yt-dlp-docker

宿主机要有VPN环境。

# 构建

```
docker build -t ytdlp-m3u8-web .
```

# 部署

```
docker run -d \
  --name ytdlp-web \
  -p 8081:8080 \
  -v "$(pwd)/downloads:/app/downloads" \
  setsuodu/ytdlp-m3u8-web

docker run -d --name ytdlp-web -p 8081:8080 -v "$(pwd)/downloads:/app/downloads" setsuodu/ytdlp-m3u8-web
```