set -e
FF=/c/Users/Stav/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin
OUTD=/c/Users/Stav/OpenBot/Shared/Videos/daily/2026-12-20; mkdir -p $OUTD
i=$1; slug=$2; w=2026-12-20-$i
/c/Python313/python $w/render.py $w "$(cygpath -m $FF/ffmpeg.exe)"
/c/Python313/python ../sales10x/sfx.py $w
$FF/ffmpeg -y -v error -i $w/video_only.mp4 -i $w/voice.wav -i $w/sfx.wav -filter_complex "[1:a]aresample=48000,volume=1.0[v];[2:a]aresample=48000,volume=0.5[s];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9,apad[a]" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUTD/$i-$slug.mp4"
$FF/ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv=p=0 "$OUTD/$i-$slug.mp4"
$FF/ffmpeg -v info -i "$OUTD/$i-$slug.mp4" -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"
