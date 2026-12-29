$ff = "C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
$fp = $ff -replace 'ffmpeg.exe','ffprobe.exe'
$root = "C:\Users\Stav\OpenBot\Agents\agent-2f83d313-49b5-423e-b46e-a2f0840076c1\daily-sales"
$out = "C:\Users\Stav\OpenBot\Shared\Videos\daily\2026-12-29"
$names = @{1="1-customer-conversations-cost-of-delay";2="2-answer-customer-doubts-fast";3="3-money-mindset-assets-first"}
foreach ($k in 1,2,3) {
  $d = "$root\2026-12-29-$k"
  Remove-Item "$d\prev_*.png" -ErrorAction SilentlyContinue
  & C:\Python313\python "$root\stick\black_gen.py" $d "29-$k" $ff
  powershell -NoProfile -File "$root\stick\mix.ps1" $d "$out\$($names[$k]).mp4"
  "$k " + (& $fp -v error -show_entries stream=width,height,duration,codec_type -of csv=p=0 "$out\$($names[$k]).mp4") -join " "
  (& $ff -hide_banner -i "$out\$($names[$k]).mp4" -af volumedetect -f null NUL 2>&1 | Select-String "max_volume|mean_volume") -join " "
}
"ALLDONE"
