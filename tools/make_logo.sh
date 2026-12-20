#!/bin/bash
# Cut the original Sveosoft logo (src/art/orig/logo-orig.png, 6350x2140) into the sizes the site uses.
set -e
cd "$(dirname "$0")/../src"
O=art/orig/logo-orig.png
# word mark without the tagline (the same crop the old Wix header used)
sips -c 1505 6241 --cropOffset 0 54 "$O" --out art/mark-big.png >/dev/null
sips --resampleWidth 640 art/mark-big.png --out logo-mark.png >/dev/null
# full logo with "AUTOMATION OF BUSINESS PROCESSES"
sips --resampleWidth 760 "$O" --out logo-full.png >/dev/null
# the target emblem alone: src/art/emblem.html cuts it out of the original with headless Chrome
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="${TMPDIR:-/tmp}/sveo-chrome" \
  --default-background-color=00000000 --window-size=1400,1280 \
  --screenshot="$PWD/art/emblem-big.png" "file://$PWD/art/emblem.html" 2>/dev/null
sips -Z 560 art/emblem-big.png --out emblem.png >/dev/null
# icons: the emblem on the dark brand background
sips -Z 140 art/emblem-big.png --out art/em-s.png >/dev/null
sips -p 180 180 --padColor 0A1222 art/em-s.png --out apple-touch-icon.png >/dev/null
sips -Z 38 art/emblem-big.png --out art/em-xs.png >/dev/null
sips -p 48 48 --padColor 0A1222 art/em-xs.png --out favicon-48.png >/dev/null
sips -Z 400 art/emblem-big.png --out art/em-m.png >/dev/null
sips -p 512 512 --padColor 0A1222 art/em-m.png --out logo.png >/dev/null
ls -la logo-mark.png logo-full.png emblem.png apple-touch-icon.png favicon-48.png logo.png
