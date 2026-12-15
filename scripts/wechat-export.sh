#!/usr/bin/env bash
# [INPUT]: 本轮横图、新目录、可选的独立方图。依赖 ImageMagick 7。
# [OUTPUT]: 两张横图、一张方图及两张缩略图。
# [POS]: 公众号模式的本地导出步骤。构图和文字由生图与目检负责。
# [PROTOCOL]: Update this header on change, then check AGENTS.md
set -euo pipefail
umask 077
if (( $# < 2 || $# > 3 )); then
  echo '用法：wechat-export.sh 横图 新输出目录 [独立方图]' >&2
  exit 2
fi
command -v magick >/dev/null || { echo '需要 ImageMagick 7' >&2; exit 1; }
wide=$1
out=$2
square=${3:-}
check_image() {
  local file=$1 kind=$2 w h
  [[ -f "$file" ]] || { echo "找不到图片 $file" >&2; return 1; }
  read -r w h < <(magick "$file" -auto-orient -format '%w %h\n' info:)
  if [[ $kind == wide ]]; then
    (( w >= 900 && h >= 383 && 100*w >= 220*h && 100*w <= 252*h )) ||
      { echo '请先生成接近 2.35:1 且不小于 900×383 的横图' >&2; return 1; }
  else
    (( w == h && w >= 383 )) || { echo '独立方图须为正方形且至少 383 像素' >&2; return 1; }
  fi
}
check_image "$wide" wide
if [[ -n "$square" ]]; then check_image "$square" square; fi
mkdir -p "$(dirname "$out")"
mkdir "$out" || { echo '请换用新的导出目录，保留上一版' >&2; exit 1; }
jpeg=(-auto-orient -colorspace sRGB -background white -alpha remove -alpha off -strip -sampling-factor 4:4:4 -quality 95)
magick "$wide" "${jpeg[@]}" -resize '1800x766^' -gravity center -extent 1800x766 "$out/wide.jpg"
magick "$out/wide.jpg" -resize 900x383 -quality 95 "$out/standard.jpg"
# 无论是否提供方图，始终从实际横封验证居中裁切。
magick "$out/wide.jpg" -gravity center -crop 766x766+0+0 +repage -resize 152x152 "$out/auto-crop.png"
if [[ -n "$square" ]]; then
  magick "$square" "${jpeg[@]}" -resize '1080x1080>' "$out/square.jpg"
else
  magick "$out/wide.jpg" -gravity center -crop 766x766+0+0 +repage -quality 95 "$out/square.jpg"
fi
magick "$out/square.jpg" -resize 152x152 "$out/share.png"
magick identify -ping -format '%f %wx%h %b\n' "$out"/*.jpg "$out"/*.png
