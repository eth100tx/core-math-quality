import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.patch_notice import check, package, sha, validate_patches

RAW = b"--- a/example.c\n+++ b/example.c\n@@ -1 +1 @@\n-old\n+new\n"
META = dict(base="a"*40, scope="Example", upstream="Example upstream MIT",
            tested="Fixture", limits="No numerical claim", status="Test only",
            evidence="https://github.com/eth100tx/core-math-quality/tree/"+"b"*40+"/tests")


class PatchNoticeTests(unittest.TestCase):
    def test_roundtrip(self):
        packaged = package(RAW, META)
        self.assertEqual(check(packaged), RAW)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/"example.c"
            path.write_bytes(b"old\n")
            for args in [["--check"], []]:
                subprocess.run(["git", "-c", "core.autocrlf=false", "apply", *args, "-"],
                               input=packaged, cwd=directory, check=True)
            self.assertEqual(path.read_bytes(), b"new\n")

    def test_reject_incomplete(self):
        data = package(RAW, META)
        for bad in (RAW, data.replace(b"MIT License", b""),
                    data.replace(b"+new", b"+bad"), data.replace(b"\n", b"\r\n"),
                    data.replace(b"eth100tx\n", b"other\n")):
            with self.assertRaises(ValueError):
                check(bad)
        for override in (dict(base="HEAD"), dict(scope=""), dict(status="pending\nhidden"),
                         dict(evidence=META["evidence"].replace("b"*40, "main"))):
            with self.assertRaises(ValueError):
                package(RAW, {**META, **override})

    def test_exact_legacy_exception(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root/"config").mkdir()
            (root/"config/legacy-patches.json").write_text(json.dumps({"old.patch": sha(RAW)}))
            path = root/"old.patch"
            path.write_bytes(RAW)
            validate_patches(root)
            path.write_bytes(RAW+b"\n")
            with self.assertRaises(ValueError):
                validate_patches(root)
            path.write_bytes(RAW)
            (root/"other.diff").write_bytes(RAW)
            with self.assertRaises(ValueError):
                validate_patches(root)
