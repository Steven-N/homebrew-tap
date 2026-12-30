import hashlib
import unittest

from update import TARGETS, render


class FormulaTest(unittest.TestCase):
    def setUp(self):
        self.files = {f"c2blood-1.2.3-{t}.tar.gz": t.encode() for t in TARGETS}
        self.sums = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                            for name, data in self.files.items())

    def test_platforms(self):
        formula = render("1.2.3", self.sums, self.files.__getitem__)
        self.assertIn('version "1.2.3"', formula)
        self.assertNotIn("@", formula)
        for filename, data in self.files.items():
            self.assertIn(filename.replace("1.2.3", "#{version}") + '"\n      sha256 "'
                          + hashlib.sha256(data).hexdigest() + '"', formula)

    def test_reject_bad_assets(self):
        for sums in ("", self.sums * 2, self.sums.splitlines()[0]):
            with self.assertRaises(ValueError):
                render("1.2.3", sums, self.files.__getitem__)
        with self.assertRaises(ValueError):
            render("1.2.3", self.sums, lambda name: b"corrupt")

    def test_reject_prerelease(self):
        with self.assertRaises(ValueError):
            render("1.2.3-rc.1", self.sums, self.files.__getitem__)
