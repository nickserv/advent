import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import utils


class TestUtils(unittest.TestCase):
    def test_parse_lines(self):
        self.assertEqual(utils.parse_lines(int, "1\n2\n3"), [1, 2, 3])
        self.assertEqual(
            utils.parse_lines(str.upper, "hello\nworld"), ["HELLO", "WORLD"]
        )

    def test_read_input(self):
        with TemporaryDirectory() as tmpdir:
            resources_dir = Path(tmpdir) / "resources"
            resources_dir.mkdir()
            test_file = resources_dir / "1.txt"
            test_file.write_text("test content", "utf8")

            # Temporarily change working directory for this test
            original_cwd = os.getcwd()
            try:
                os.chdir(tmpdir)
                content = utils.read_input(1)
                self.assertEqual(content, "test content")
            finally:
                os.chdir(original_cwd)
