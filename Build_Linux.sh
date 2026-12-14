#!/bin/sh
# Usage: ./Build_Linux.sh [--no-stamp]
#   --no-stamp  keep the current version and build time, e.g. to build the Linux bundle
#               of a release already stamped by Build_Windows.bat
stamp=yes
case "$1" in
  "") ;;
  --no-stamp) stamp=no ;;
  *) echo "Usage: ./Build_Linux.sh [--no-stamp]"; exit 2 ;;
esac
cd "$(dirname "$0")" || exit 1
if [ ! -x .venv/bin/python ]; then
  echo "Run Setup_Linux.sh first."
  exit 2
fi
set -e
.venv/bin/python -m pip install pyinstaller markdown
# Version = compilation date (2026.12.09; 2026.12.09.1, .2, ... for the next builds the same day) and build time.
if [ "$stamp" = yes ]; then .venv/bin/python tools/stamp_version.py; fi
.venv/bin/python -m PyInstaller --noconfirm --clean EffSuite.spec
cp README.md RELEASE_NOTES.md THIRD_PARTY_NOTICES.md dist/EffSuite/
mkdir -p dist/EffSuite/docs
cp docs/*.md dist/EffSuite/docs/
.venv/bin/python tools/docs_to_html.py dist/EffSuite
cp src/effsuite/assets/templates/Material_Composition.xlsx dist/EffSuite/
echo "GUI and CLI executables are in dist/EffSuite."
