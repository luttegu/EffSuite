"""EffSuite — Gamma spectrometry efficiency transfer and coincidence summing suite."""

# Build_Windows.bat sets both (tools/stamp_version.py): the version is the compilation date, YYYY.MM.DD, then
# YYYY.MM.DD.1, .2, ... for the next builds the same day; the build time is shown in the main window title
# ("" before the first compilation).
__version__ = "2026.12.09.2"
__build_time__ = "2026-12-09 16:32"

import os

# numpy's OpenBLAS reserves a buffer per CPU thread at import: about 750 MB of committed
# memory on a 24-thread PC. EffSuite does almost no linear algebra, so one thread costs
# nothing. Set before any submodule imports numpy; a value set by the user is kept.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
