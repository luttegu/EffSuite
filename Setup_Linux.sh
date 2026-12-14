#!/bin/sh
# Usage: ./Setup_Linux.sh [PYTHON]   (default: python3, 3.11 or later)
# Installs the missing system packages (Debian/Ubuntu: apt, Fedora/RHEL: dnf), then creates .venv.
cd "$(dirname "$0")" || exit 1

# libgfortran: runtime of the Fortran engines. glib, xcb, wayland, xkbcommon, EGL/GL, fontconfig, dbus:
# libraries the PySide6 wheel expects from the system. binutils and libpython (Debian packages it
# apart from python3): for PyInstaller (Build_Linux.sh).
if command -v apt-get >/dev/null 2>&1; then
  # libglib2.0-bin and libpython3-dev keep their names across releases and pull in the versioned
  # libraries (libglib2.0-0 became libglib2.0-0t64 in Debian 13 and Ubuntu 24.04).
  packages="python3 python3-venv libpython3-dev libgfortran5 binutils libglib2.0-bin libxcb-cursor0
    libxkbcommon-x11-0 libegl1 libgl1 libwayland-cursor0 libwayland-egl1 libfontconfig1 libdbus-1-3
    libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-shape0
    libxcb-xinerama0 libxcb-xkb1"
  installed() { dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q "install ok installed"; }
  # A fresh Debian/Ubuntu may have an empty or stale package index.
  install_packages() { $sudo apt-get update && $sudo apt-get install -y "$@"; }
elif command -v dnf >/dev/null 2>&1; then
  packages="python3 libgfortran binutils glib2 xcb-util-cursor libxkbcommon-x11 mesa-libEGL mesa-libGL
    libwayland-cursor libwayland-egl fontconfig dbus-libs xcb-util-wm xcb-util-image xcb-util-keysyms
    xcb-util-renderutil"
  installed() { rpm -q --whatprovides "$1" >/dev/null 2>&1; }
  install_packages() { $sudo dnf install -y "$@"; }
else
  echo "[WARN] Neither apt-get nor dnf found: install Python 3.11+, libgfortran and the Qt xcb libraries yourself."
  packages=""
fi

sudo=sudo
[ "$(id -u)" -eq 0 ] && sudo=""
missing=""
for p in $packages; do installed "$p" || missing="$missing $p"; done
if [ -n "$missing" ]; then
  echo "[INFO] Installing system packages:$missing"
  install_packages $missing || {
    echo "[ERROR] Package installation failed. Install them yourself, then run this script again:$missing"
    exit 1
  }
fi

if ! "${1:-python3}" tools/setup_environment.py; then
  echo "[ERROR] Setup failed. Read the error above."
  exit 1
fi
echo "Ready. Start the GUI with .venv/bin/effsuite-gui, the CLI with .venv/bin/effsuite. Build with ./Build_Linux.sh."
