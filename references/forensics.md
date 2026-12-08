# 取证命令

来源：Eric（@LiEvancool）2026 年 12 月 7 日长文《用 Muse 1:1 复刻爆款视频》。把 source.mp4 换成实际文件名，输出文件名只用英文、数字和下划线。

## 查清真实分辨率、帧率和精确时长

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of default=nw=1 source.mp4
```

## 导出纯英文名首帧和每秒 2 帧的 4x3 抽帧拼图

```bash
ffmpeg -y -v error -ss 0.0 -i source.mp4 -frames:v 1 first_frame_clean.png
ffmpeg -y -v error -i source.mp4 -vf "fps=2,scale=360:-1,tile=4x3" -frames:v 1 contact_sheet.jpg
```

第 0 秒黑屏时自动后移找清晰帧再导出首帧。

## 单独导出 16k 单声道 WAV 音轨

```bash
ffmpeg -y -v error -i source.mp4 -vn -ac 1 -ar 16000 audio_16k.wav
```

用来核对真实原声和卡点。

## 拼接分段

list.txt 内容示例：

```text
file 'seg1.mp4'
file 'seg2.mp4'
```

拼接命令：

```bash
ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -crf 18 -c:a aac merged.mp4
```

强节拍歌曲在剪映里把原曲或导出的 audio_16k.wav 对齐到合并后第一拍。

## 拉片来源

- yt-dlp 可从公开 X 或 YouTube 链接拉最高画质 MP4。
- 抖音站内链接会被新 Cookie 与风控挡住，改在手机或电脑上另存为 MP4。
- Mac 安装：brew install ffmpeg。
