$ff = "C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
$fp = $ff -replace 'ffmpeg.exe','ffprobe.exe'
$root = "C:\Users\Stav\OpenBot\Agents\agent-2f83d313-49b5-423e-b46e-a2f0840076c1\daily-sales"
$out = "C:\Users\Stav\OpenBot\Shared\Videos\black-redo"; New-Item -ItemType Directory -Force $out | Out-Null
foreach ($k in "25-1","25-2","25-3","26-1","26-2","26-3","27-1","27-2","27-3","28-1","28-2","28-3") {
  $d = "$root\2026-12-$($k.Substring(0,2))-$($k.Substring(3))"
  if (Test-Path "$d\sfx.wav") { Remove-Item "$d\sfx.wav" }
  & C:\Python313\python "$root\stick\black_gen.py" $d $k $ff
  powershell -NoProfile -File "$root\stick\mix.ps1" $d "$out\black-$k.mp4"
  "$k " + (& $fp -v error -show_entries stream=width,height,duration,codec_type -of csv=p=0 "$out\black-$k.mp4") -join " "
  (& $ff -hide_banner -i "$out\black-$k.mp4" -af volumedetect -f null NUL 2>&1 | Select-String "max_volume|mean_volume") -join " "
}
"ALLDONE"
