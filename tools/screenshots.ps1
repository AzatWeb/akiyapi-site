# Doğrulama ekran görüntüleri (Microsoft Edge headless).
# Önce sunucuyu başlatın (python build.py --serve veya python -m http.server 8000 --directory dist), sonra:
#   powershell -ExecutionPolicy Bypass -File tools\screenshots.ps1
param([string]$Base = "http://localhost:8000")
$root = Split-Path $PSScriptRoot -Parent
$edge = @("C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "C:\Program Files\Microsoft\Edge\Application\msedge.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
$out = Join-Path $root "screenshots"
New-Item -ItemType Directory -Force $out | Out-Null
Copy-Item (Join-Path $PSScriptRoot "_shot.html") (Join-Path $root "dist\_shot.html") -Force   # geçici yardımcı

# ad, sayfa, hedef seçici, üst boşluk, pencere boyutu
$shots = @(
  @("01-anasayfa-hero-1440x900.png",       "/index.html",                              "",                "0",  "1440,900"),
  @("02-projeler-1440x900.png",            "/index.html",                              "#projeler",       "0",  "1440,900"),
  @("02b-hizmetler-1440x900.png",          "/index.html",                              "#hizmetler",      "0",  "1440,900"),
  @("03-sss-1440x900.png",                 "/index.html",                              "#sss",            "0",  "1440,900"),
  @("03b-bolgeler-1440x900.png",           "/index.html",                              "#bolgeler",       "0",  "1440,900"),
  @("03c-hakkimizda-surec-1440x900.png",   "/hakkimizda/index.html",                   "#surec",          "0",  "1440,900"),
  @("04-iletisim-anasayfa-1440x900.png",   "/index.html",                              "#iletisim",       "0",  "1440,900"),
  @("05-hizmet-sayfasi-1440x900.png",      "/hizmetler/tadilat-renovasyon/index.html", "",                "0",  "1440,900"),
  @("06-hizmet-sayfasi-icerik-1440x900.png","/hizmetler/tadilat-renovasyon/index.html", ".content-grid",   "120","1440,900"),
  @("07-iletisim-form-1440x900.png",       "/iletisim/index.html",                     ".contact-page",   "110","1440,900"),
  @("08-mobil-anasayfa-390x844.png",       "/index.html",                              "",                "0",  "390,844"),
  @("09-mobil-projeler-390x844.png",       "/index.html",                              "#projeler",       "0",  "390,844"),
  @("09b-mobil-hizmetler-390x844.png",     "/index.html",                              "#hizmetler",      "0",  "390,844"),
  @("10-mobil-form-390x844.png",           "/iletisim/index.html",                     ".form",           "80", "390,844"),
  @("11-mobil-360x640.png",                "/index.html",                              "",                "0",  "360,640"),
  @("12-kisa-ekran-1280x600.png",          "/index.html",                              "",                "0",  "1280,600")
)
foreach ($s in $shots) {
  $file = Join-Path $out $s[0]
  $t = [uri]::EscapeDataString($s[2])
  $w, $h = $s[4].Split(",")
  $url = "$Base/_shot.html?u=$([uri]::EscapeDataString($s[1]))&t=$t&o=$($s[3])&w=$w&h=$h"
  & $edge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=$($s[4]) --virtual-time-budget=4500 --screenshot="$file" $url 2>$null | Out-Null
  Write-Output ("{0,-42} {1}" -f $s[0], $(if (Test-Path $file) { "{0} KB" -f [math]::Round((Get-Item $file).Length / 1KB) } else { "HATA" }))
}
Remove-Item (Join-Path $root "dist\_shot.html") -Force   # yardımcıyı kaldır
