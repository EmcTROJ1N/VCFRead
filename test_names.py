import unittest

from VCFContact import VCFContact


class NameTest(unittest.TestCase):
    def test_note_and_nickname_are_not_name_fields(self):
        card = VCFContact(
            "BEGIN:VCARD\nVERSION:3.0\nNOTE:first\nNICKNAME:AJ\n"
            "N:Jones;Alex;;;\nEND:VCARD"
        )
        self.assertEqual(card.Name["LastName"], "Jones")
        self.assertEqual(card.Name["FirstName"], "Alex")
        self.assertEqual(card.Notes, ["first"])

    def test_formatted_name_alone_does_not_require_an_n_field(self):
        card = VCFContact("BEGIN:VCARD\nVERSION:4.0\nFN:Alex Jones\nEND:VCARD")
        self.assertEqual(card.Name["FirstName"], "Alex Jones")
        self.assertEqual(card.Name["LastName"], "")
