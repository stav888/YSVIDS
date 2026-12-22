# Usage: mix.ps1 <dayfolder> <out.mp4>   (folder has video_only.mp4, voice.wav; music.wav is made here; optional sfx.json -> sound effects)
param($Dir, $Out)
$ff = "C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
$fp = $ff -replace 'ffmpeg.exe','ffprobe.exe'
$vdur = [double](& $fp -v error -show_entries format=duration -of csv=p=0 "$Dir\video_only.mp4")
$dur = [math]::Ceiling($vdur) + 1
$seed = Get-Random -Minimum 1 -Maximum 99
& C:\Python313\python "$PSScriptRoot\music.py" $Dir $dur $seed
$ins = @("-i","$Dir\video_only.mp4","-i","$Dir\voice.wav","-i","$Dir\music.wav")
$fc = "[1:a]aresample=48000,apad=whole_dur=$vdur,asplit[v1][v2];[2:a]aresample=48000,volume=0.5[m];[m][v2]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];"
if (Test-Path "$Dir\sfx.json") {
  & C:\Python313\python "$PSScriptRoot\sfx.py" $Dir $dur
  $ins += @("-i","$Dir\sfx.wav")
  $fc += "[3:a]aresample=48000,volume=0.55[fx];[v1][md][fx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.85:level=0[a]"
} else {
  $fc += "[v1][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.85:level=0[a]"
}
& $ff -y -v error @ins -filter_complex $fc -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $Out
