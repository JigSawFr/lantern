"""What a `nup` is (SPEC.md Annex A.1): a package that is placed on the SD card, never installed. The reference
server gives it `requires` `sd-launcher`; the client reference says where it writes it, and in which parts.

    python3 -m unittest discover -s tests

Each test names the requirements it checks (SPEC.md § 3.5).
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "conformance"))

import lantern_client as client

from server import lantern_server as ls

NUP = "Frostline Tales [0100ABCD00010000][v196608].nup"


def vector(name):
    return json.loads((ROOT / "vectors" / f"{name}.json").read_text(encoding="utf-8"))


class Placement(unittest.TestCase):
    def test_vectors(self):
        """L-A.1-2, L-A.1-4: the vectors' names and parts are what the reference gives."""
        for c in vector("nup-placement")["cases"]:
            got = client.nup_files(c["title"], c["app_id"], c["version_code"], c["size"], c["fat32"])
            self.assertEqual(got, c["files"], c["name"])

    def test_shape(self):
        """L-A.1-2, L-A.1-4: under /Games/, no forbidden character, parts in order, none above FAT32's limit,
        every file name under 255 bytes, and the parts add up to the size."""
        for c in vector("nup-placement")["cases"]:
            files = c["files"]
            self.assertEqual(sum(f["size"] for f in files), c["size"], c["name"])
            for f in files:
                self.assertIsNone(client.path_problem(f["path"]), c["name"])
                self.assertTrue(f["path"].startswith("/Games/"), c["name"])
                self.assertLess(len(f["path"].rsplit("/", 1)[1].encode()), 256, c["name"])
                if c["fat32"]:
                    self.assertLessEqual(f["size"], 4294967295, c["name"])
                for ch in '*?<>|':
                    self.assertNotIn(ch, f["path"], c["name"])
            if len(files) > 1:
                self.assertEqual([f["path"][-4:] for f in files], [f".{i:03d}" for i in range(1, len(files) + 1)])
            else:
                self.assertTrue(files[0]["path"].endswith(".nup"), c["name"])


class Server(unittest.TestCase):
    def test_a_nup_says_sd_launcher(self):
        """L-A.1-1: whatever its entry says, a .nup has `sd-launcher` in its requires, and the format is served."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "library"
            root.mkdir()
            (root / NUP).write_bytes(b"NUP0" + bytes(60))
            (root / "library.json").write_text(json.dumps({"schema": 1, "apps": [
                {"file": NUP, "requires": ["sigpatch"], "includes": [{"app_id": "0100ABCD00010800", "version_code": 196608}]}]}))
            lib = ls.Library(root, Path(tmp) / "state.json")
            lib.scan(initial=True)
            apps = [e["doc"] for e in lib.apps.values()]
        self.assertEqual(len(apps), 1)
        self.assertEqual(apps[0]["format"], "nup")
        self.assertEqual(apps[0]["requires"], ["sigpatch", "sd-launcher"])
        self.assertEqual(apps[0]["includes"], [{"app_id": "0100ABCD00010800", "version_code": 196608}])

    def test_without_an_entry(self):
        """L-A.1-1: a .nup found by its name alone has requires `sd-launcher`."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "library"
            root.mkdir()
            (root / NUP).write_bytes(b"NUP0" + bytes(60))
            lib = ls.Library(root, Path(tmp) / "state.json")
            lib.scan(initial=True)
            apps = [e["doc"] for e in lib.apps.values()]
        self.assertEqual([a["requires"] for a in apps], [["sd-launcher"]])


if __name__ == "__main__":
    unittest.main()
