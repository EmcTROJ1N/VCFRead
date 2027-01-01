import tempfile
import unittest
from pathlib import Path

from VCFCollection import VCFCollection


class DuplicateTest(unittest.TestCase):
    def test_shared_phone_merges_contact_data_once(self):
        first = "N:A;First;;;\nTEL:12345\nCATEGORIES:Home\nBDAY:2000-01-01"
        last = "N:B;Last;;;\nTEL:12345\nCATEGORIES:Work\nEMAIL:b@example.org"
        other = "N:C;Other;;;\nTEL:98765"
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.vcf"
            path.write_text("".join(
                f"BEGIN:VCARD\nVERSION:3.0\n{fields}\nEND:VCARD\n"
                for fields in (first, last, other)
            ), encoding="utf-8")
            contacts = VCFCollection(path)
        contacts.DeleteDuplicates()
        contacts.DeleteDuplicates()
        merged, separate = contacts
        self.assertEqual(merged.Caterories, ["Work", "Home"])
        self.assertEqual(merged.BDay, "2000-01-01")
        self.assertEqual(merged.EMails, ["b@example.org"])
        self.assertEqual(separate.PhoneNumbers, ["98765"])
