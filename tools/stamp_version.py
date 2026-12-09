"""Set the EffSuite version to the compilation date; run by Build_Windows.bat before PyInstaller.

The version becomes the date of the build, YYYY.MM.DD (2026.12.09).  When the version already is that date, a
build number is added: 2026.12.09.1, then 2026.12.09.2, and so on.  It is written into every file that records it
(tools/set_version.py).  __build_time__ of src/effsuite/__init__.py becomes the date and time of the build,
YYYY-MM-DD HH:MM (local time), shown in the title of the main window.
"""

from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import set_version  # noqa: E402

INIT_FILE = set_version.ROOT / "src/effsuite/__init__.py"


def next_version(current: str, today: datetime.date) -> str:
    """The version of a build on `today` after the version `current`."""
    date = today.strftime("%Y.%m.%d")
    match = re.fullmatch(re.escape(date) + r"(?:\.(\d+))?", current)
    if match is None:
        return date
    return f"{date}.{int(match.group(1) or 0) + 1}"


def stamp_build_time(now: datetime.datetime, path: Path = INIT_FILE) -> None:
    """Write the build time `now` into __build_time__ of `path`."""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r'^__build_time__\s*=\s*"[^"]*"', f'__build_time__ = "{now:%Y-%m-%d %H:%M}"', text,
                  count=1, flags=re.M)
    path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    now = datetime.datetime.now()
    set_version.set_version(next_version(set_version.get_current_version(), now.date()))
    stamp_build_time(now)
    sys.exit(0)
