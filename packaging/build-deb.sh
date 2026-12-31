#!/usr/bin/env bash
set -euo pipefail

VERSION="1.0.0"
PKG_NAME="litioptionless"
ARCH="all"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_DIR="$(mktemp -d)"
PKG_DIR="$BUILD_DIR/${PKG_NAME}_${VERSION}_${ARCH}"

mkdir -p "$PKG_DIR/DEBIAN"
mkdir -p "$PKG_DIR/opt/LiTiOptionless"
mkdir -p "$PKG_DIR/usr/bin"
mkdir -p "$PKG_DIR/usr/share/applications"
mkdir -p "$PKG_DIR/usr/share/icons/hicolor/scalable/apps"
mkdir -p "$PKG_DIR/usr/share/pixmaps"

cp -a "$ROOT_DIR"/*.py "$ROOT_DIR"/*.svg "$ROOT_DIR"/*.png "$ROOT_DIR"/*.json "$ROOT_DIR"/*.sh \
      "$ROOT_DIR"/LICENSE "$ROOT_DIR"/README.md "$ROOT_DIR"/SPEZIAL_BUBBLES_GUIDE.md \
      "$ROOT_DIR"/locales "$ROOT_DIR"/plugins "$PKG_DIR/opt/LiTiOptionless/"
chmod +x "$PKG_DIR/opt/LiTiOptionless/start.sh" "$PKG_DIR/opt/LiTiOptionless/install.sh"

cat > "$PKG_DIR/usr/bin/litioptionless" << 'EOF'
#!/usr/bin/env bash
exec /opt/LiTiOptionless/start.sh "$@"
EOF
chmod 755 "$PKG_DIR/usr/bin/litioptionless"

cp "$ROOT_DIR/litio-icon.svg" "$PKG_DIR/usr/share/icons/hicolor/scalable/apps/litioptionless.svg"
cp "$ROOT_DIR/litio-icon.png" "$PKG_DIR/usr/share/pixmaps/litioptionless.png"

cat > "$PKG_DIR/usr/share/applications/litioptionless.desktop" << 'EOF'
[Desktop Entry]
Name=LiTiOptionless
Comment=Wireless MX Master Suite & Live Orbit for Linux
Exec=/opt/LiTiOptionless/start.sh
Icon=litioptionless
Terminal=false
Type=Application
Categories=Utility;Settings;HardwareSettings;
EOF

cat > "$PKG_DIR/DEBIAN/control" << EOF
Package: ${PKG_NAME}
Version: ${VERSION}
Section: utils
Priority: optional
Architecture: ${ARCH}
Maintainer: s0me1sp3c14l <s0me1sp3c14l@https://github.com>
Homepage: https://github.coms0me1sp3c14l/LiTiOptionless
Depends: python3, python3-pyqt6, python3-evdev, python3-pynput, python3-gi, gir1.2-atspi-2.0
Recommends: logiops
Description: Native PyQt6 configurator and low-latency HID++ daemon for Logitech MX Master mice
 LiTiOptionless provides interactive button mapping, SmartShift tuning,
 MX Master 4 haptics, and a modular 8-slot Bubble Orbit for Linux.
EOF

OUT_DEB="$ROOT_DIR/${PKG_NAME}_${VERSION}_${ARCH}.deb"
dpkg-deb --build --root-owner-group "$PKG_DIR" "$OUT_DEB"
rm -rf "$BUILD_DIR"
echo "Built: $OUT_DEB"
