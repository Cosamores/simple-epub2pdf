#!/usr/bin/env bash
set -euo pipefail
# Create .app bundle and DMG for macOS
APP_NAME=epub2pdf
BUNDLE_DIR=${APP_NAME}.app/Contents/MacOS
mkdir -p "$BUNDLE_DIR"
cp dist/epub2pdf "$BUNDLE_DIR/$APP_NAME"
# Copy icon if provided
if [ -f assets/icon.icns ]; then
  mkdir -p ${APP_NAME}.app/Contents/Resources
  cp assets/icon.icns ${APP_NAME}.app/Contents/Resources/
fi
# Create Info.plist
cat > ${APP_NAME}.app/Contents/Info.plist <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple Computer//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleExecutable</key>
  <string>${APP_NAME}</string>
  <key>CFBundleIdentifier</key>
  <string>com.example.${APP_NAME}</string>
  <key>CFBundleName</key>
  <string>${APP_NAME}</string>
  <key>CFBundleVersion</key>
  <string>1.0</string>
  <key>CFBundleIconFile</key>
  <string>icon.icns</string>
</dict>
</plist>
EOF

hdiutil create -volname ${APP_NAME} -srcfolder ${APP_NAME}.app -ov -format UDZO dist-installer/${APP_NAME}.dmg
