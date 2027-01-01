import unittest

from VCFContact import VCFContact


class FoldTest(unittest.TestCase):
    def test_short_folded_properties(self):
        for newline in ("\n", "\r\n"):
            with self.subTest(newline=newline):
                data = newline.join((
                    "BEGIN:VCARD", "VERSION:3.0", "N:Jones;Alex;;;",
                    "NOTE:one", "  two", "\t three", "EMAIL:a@exam",
                    " ple.org", "END:VCARD",
                ))
                contact = VCFContact(data)
                self.assertEqual(contact.Notes, ["one two three"])
                self.assertEqual(contact.EMails, ["a@example.org"])
