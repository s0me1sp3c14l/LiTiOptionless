#!/usr/bin/env bash
set -e
SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="${APP_DIR:-/opt/LiTiOptionless}"
if command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update
    sudo apt-get install -y python3-pyqt6 python3-pyqt6.qtsvg python3-evdev python3-pynput python3-gi gir1.2-atspi-2.0 libnotify-bin fonts-noto-color-emoji xdotool x11-utils playerctl brightnessctl
    sudo apt-get install -y logid 2>/dev/null || sudo apt-get install -y logiops 2>/dev/null || echo "Hinweis: logid/logiops nicht in apt gefunden (MX Master 4 Bridge läuft nativ)."
elif command -v dnf >/dev/null 2>&1; then
    sudo dnf install -y python3-pyqt6 python3-evdev python3-pynput xdotool xprop playerctl brightnessctl
    sudo dnf install -y logiops 2>/dev/null || echo "Hinweis: logiops optional (MX Master 4 Bridge läuft nativ)."
elif command -v pacman >/dev/null 2>&1; then
    sudo pacman -S --needed --noconfirm python-pyqt6 python-evdev python-pynput xdotool xorg-xprop playerctl brightnessctl
elif command -v zypper >/dev/null 2>&1; then
    sudo zypper install -y python3-qt6 python3-evdev python3-pynput xdotool xprop playerctl brightnessctl
fi
if [ "$SRC_DIR" != "$APP_DIR" ]; then
    sudo mkdir -p "$APP_DIR"
    sudo cp -r "$SRC_DIR"/* "$APP_DIR"/
    sudo chown -R "$USER:$USER" "$APP_DIR"
fi
sudo chmod +x "$APP_DIR/gui.py" "$APP_DIR/litio_daemon.py" "$APP_DIR/start.sh" "$APP_DIR/orbit_ring.py"
sudo ln -sf "$APP_DIR/start.sh" /usr/local/bin/litio
cat << 'UDEVEOF' | sudo tee /etc/udev/rules.d/99-litio-bolt.rules >/dev/null
# Any device bound to the Linux Logitech HID++ driver (Bluetooth, Bolt, Unifying, USB)
SUBSYSTEM=="hidraw", DRIVERS=="logitech-hidpp-device", MODE="0660", GROUP="input", TAG+="uaccess"
# Fallback for Logitech receivers/devices before hidpp binding (USB & Bluetooth)
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="046d", MODE="0660", GROUP="input", TAG+="uaccess"
SUBSYSTEM=="hidraw", ENV{HID_ID}=="0005:0000046D:*", MODE="0660", GROUP="input", TAG+="uaccess"
# Virtual input device for gesture/shortcut injection
KERNEL=="uinput", MODE="0660", GROUP="input", TAG+="uaccess"
UDEVEOF
sudo udevadm control --reload-rules 2>/dev/null || true
sudo udevadm trigger --subsystem-match=hidraw 2>/dev/null || true
sudo udevadm trigger --subsystem-match=misc --sysname-match=uinput 2>/dev/null || true
sudo usermod -aG input "$USER" 2>/dev/null || true
sudo mkdir -p /usr/share/icons/hicolor/scalable/apps /usr/share/icons/hicolor/256x256/apps
sudo cp "$APP_DIR/litio-icon.svg" /usr/share/icons/hicolor/scalable/apps/LiTiOptionless.svg
sudo cp "$APP_DIR/litio-icon.png" /usr/share/icons/hicolor/256x256/apps/LiTiOptionless.png
sudo gtk-update-icon-cache -f /usr/share/icons/hicolor 2>/dev/null || true
mkdir -p ~/.local/share/applications
cat << 'DESKTOP' > ~/.local/share/applications/LiTiOptionless.desktop
[Desktop Entry]
Name=LiTiOptionless
Comment=Linux Mouse & Gesture Configuration Tool
Exec=/usr/local/bin/litio
Icon=LiTiOptionless
Terminal=false
Type=Application
Categories=Settings;HardwareSettings;
DESKTOP
update-desktop-database ~/.local/share/applications 2>/dev/null || true
echo "Installation abgeschlossen! Starte mit: litio"
