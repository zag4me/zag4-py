import unittest

import zag4


class Zag4Tests(unittest.TestCase):
    def test_official_vector(self):
        self.assertEqual(zag4.encode(-7.8532, -35.2602), "BNKY7-2KFN")
        self.assertEqual(zag4.decode("BNKY7-2KFN"), (-7.8532, -35.2602))

    def test_round_trip_at_boundaries(self):
        for coordinates in ((-90.0, -180.0), (90.0, 180.0), (0.0, 0.0)):
            self.assertEqual(zag4.decode(zag4.encode(*coordinates)), coordinates)

    def test_format_link_normalizes_and_validates(self):
        self.assertEqual(
            zag4.format_link(" bnky7 - 2kfn "),
            "https://zag4.me/BNKY7-2KFN",
        )

    def test_invalid_coordinates(self):
        for coordinates in ((-90.0001, 0.0), (0.0, 180.0001), (float("nan"), 0.0)):
            with self.subTest(coordinates=coordinates), self.assertRaises(ValueError):
                zag4.encode(*coordinates)

    def test_invalid_codes(self):
        for code in ("BNKY7", "BNKY7-2KF0", "BNKY7-2KFN-extra"):
            with self.subTest(code=code), self.assertRaises(ValueError):
                zag4.decode(code)


if __name__ == "__main__":
    unittest.main()
