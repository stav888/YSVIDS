param($Only)
$ff = "C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
$map = @{"25-1"="2026-12-25-1";"25-2"="2026-12-25-2";"25-3"="2026-12-25-3";"26-1"="2026-12-26-1";"26-2"="2026-12-26-2";"26-3"="2026-12-26-3";"27-1"="2026-12-27-1";"27-2"="2026-12-27-2";"27-3"="2026-12-27-3";"28-1"="2026-12-28-1";"28-2"="2026-12-28-2";"28-3"="2026-12-28-3"}
$root = "C:\Users\Stav\OpenBot\Agents\agent-2f83d313-49b5-423e-b46e-a2f0840076c1\daily-sales"
foreach ($k in ($Only -split ",")) {
  $d = Join-Path $root $map[$k]
  if (-not (Test-Path "$d\video_only_white.mp4")) { Copy-Item "$d\video_only.mp4" "$d\video_only_white.mp4" }
  if (Test-Path "$d\sfx.wav") { Remove-Item "$d\sfx.wav" }
  $env:PREVIEW = "0,3,8,14,22,30"; & C:\Python313\python "$root\stick\black_gen.py" $d $k $ff; Remove-Item Env:PREVIEW
  & C:\Python313\python "$root\stick\sheet_prev.py" $d
}
