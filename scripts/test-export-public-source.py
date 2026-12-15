#!/usr/bin/env python3
"""Check that the public source export retains its build and README inputs."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent


class PublicSourceExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="openreading-source-")
        cls.addClassCleanup(cls.temp.cleanup)
        cls.export = Path(cls.temp.name) / "source"
        subprocess.run(
            [sys.executable, str(ROOT / "scripts/export-public-source.py"), str(cls.export)],
            check=True,
            capture_output=True,
            text=True,
        )

    def test_vite_local_imports_are_exported(self):
        config = self.export / "vite.config.ts"
        imports = re.findall(r'from\s+["\'](\./[^"\']+)["\']', config.read_text())
        self.assertTrue(imports, "Expected local build plugins in vite.config.ts")
        for name in imports:
            with self.subTest(import_path=name):
                self.assertTrue((config.parent / name).is_file(), name)

    def test_readme_local_links_are_exported(self):
        for name in ["README.md", "README.zh-CN.md"]:
            readme = self.export / name
            for target in re.findall(r'\]\(([^\s)]+)\)', readme.read_text()):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(readme=name, target=target):
                    self.assertTrue((readme.parent / unquote(url.path)).exists(), target)


if __name__ == "__main__":
    unittest.main()
