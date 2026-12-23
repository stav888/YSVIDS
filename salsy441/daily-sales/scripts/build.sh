# usage: build.sh <work-folder> <slug> <out-dir>
set -e
FF=/c/Users/Stav/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin
mkdir -p "$3"
/c/Python313/python $1/render.py $1 "$(cygpath -m $FF/ffmpeg.exe)"
/c/Python313/python ../sales10x/sfx.py $1
$FF/ffmpeg -y -v error -i $1/video_only.mp4 -i $1/voice.mp3 -i $1/sfx.wav -filter_complex "[1:a]aresample=44100,volume=1.0,apad[v];[2:a]volume=0.8[s];[v][s]amix=inputs=2:duration=longest:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$3/$2.mp4"
$FF/ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of csv=p=0 "$3/$2.mp4"
