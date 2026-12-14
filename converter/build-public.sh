#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
OUT="${1:-$PWD/dist}"
mkdir -p "$OUT"
APP="$OUT/NFSMW2012 Converter.app"
[[ ! -e "$APP" ]] || { echo "Output already exists"; exit 1; }
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
cp -R resources/. "$APP/Contents/Resources/"
if [[ -d ../licenses ]]; then
  cp -R ../licenses "$APP/Contents/Resources/Notices"
elif [[ -d licenses ]]; then
  cp -R licenses "$APP/Contents/Resources/Notices"
else
  echo "Missing license notices"; exit 1
fi
cat > "$APP/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleExecutable</key><string>Converter</string>
<key>CFBundleIdentifier</key><string>local.nfsmw2012.converter.public</string>
<key>CFBundleName</key><string>NFSMW2012 Converter</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleVersion</key><string>3</string>
<key>CFBundleShortVersionString</key><string>0.1.0</string>
<key>LSMinimumSystemVersion</key><string>15.0</string>
<key>NSHighResolutionCapable</key><true/>
</dict></plist>
PLIST
/usr/bin/swiftc -swift-version 5 -target arm64-apple-macos15.0 -O source/Converter.swift -o "$APP/Contents/MacOS/Converter"
/usr/bin/codesign --force --sign - "$APP"
/usr/bin/codesign --verify --deep "$APP"
/usr/bin/ditto -c -k --norsrc --keepParent "$APP" "$OUT/NFSMW2012-Converter-v0.1.0-alpha-R3.zip"
unzip -tq "$OUT/NFSMW2012-Converter-v0.1.0-alpha-R3.zip"
