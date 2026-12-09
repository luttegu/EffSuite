"""Version from the compilation date (tools/stamp_version.py) and its numeric forms (tools/set_version.py)."""
import datetime
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import set_version  # noqa: E402
import stamp_version  # noqa: E402

from effsuite import updater  # noqa: E402

DAY = datetime.date(2026, 12, 9)


class StampVersionTests(unittest.TestCase):
    def test_version_is_the_date_then_a_number_per_build_of_the_same_day(self):
        self.assertEqual(stamp_version.next_version("0.6.1", DAY), "2026.12.09")
        self.assertEqual(stamp_version.next_version("2026.12.09", DAY), "2026.12.09.1")
        self.assertEqual(stamp_version.next_version("2026.12.09.1", DAY), "2026.12.09.2")
        self.assertEqual(stamp_version.next_version("2026.12.09.9", DAY), "2026.12.09.10")
        self.assertEqual(stamp_version.next_version("2026.12.08.3", DAY), "2026.12.09")

    def test_stamp_writes_build_time(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "__init__.py"
            path.write_text('"""Doc."""\n\n__version__ = "2026.12.09"\n__build_time__ = ""\n', encoding="utf-8")
            stamp_version.stamp_build_time(datetime.datetime(2026, 12, 9, 14, 32), path)
            self.assertEqual(path.read_text(encoding="utf-8"),
                             '"""Doc."""\n\n__version__ = "2026.12.09"\n__build_time__ = "2026-12-09 14:32"\n')

    def test_numeric_file_version(self):
        self.assertEqual(set_version.numeric_version("2026.12.09"), "2026.12.9.0")
        self.assertEqual(set_version.numeric_version("2026.12.09.1"), "2026.12.9.1")
        self.assertEqual(set_version.numeric_version("0.6.1"), "0.6.1.0")

    def test_dated_version_is_newer_for_the_updater(self):
        self.assertTrue(updater.is_newer("2026.12.09", "0.6.1"))
        self.assertTrue(updater.is_newer("2026.12.09.1", "2026.12.09"))
        self.assertTrue(updater.is_newer("2026.12.10", "2026.12.09.3"))


if __name__ == "__main__":
    unittest.main()
