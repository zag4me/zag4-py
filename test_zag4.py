import unittest

import zag4


class Zag4Tests(unittest.TestCase):
    def test_official_vector(self):
        self.assertEqual(zag4.encode(-15.7938, -47.8827), "AQR94-VNF7")
        self.assertEqual(zag4.decode("AQR94-VNF7"), (-15.7938, -47.8827))

    def test_ignores_digits_beyond_four_decimal_places(self):
        self.assertEqual(zag4.encode(-15.7937902, -47.8827296), "AQR94-VNF7")
        self.assertEqual(zag4.encode(-15.7938, -47.8827), "AQR94-VNF7")

    def test_round_trip_at_boundaries(self):
        for coordinates in ((-90.0, -180.0), (90.0, 180.0), (0.0, 0.0)):
            self.assertEqual(zag4.decode(zag4.encode(*coordinates)), coordinates)

    def test_format_link_normalizes_and_validates(self):
        self.assertEqual(
            zag4.format_link(" aqr94 - vnf7 "),
            "https://zag4.me/AQR94-VNF7",
        )

    def test_invalid_coordinates(self):
        for coordinates in ((-90.0001, 0.0), (0.0, 180.0001), (float("nan"), 0.0)):
            with self.subTest(coordinates=coordinates), self.assertRaises(ValueError):
                zag4.encode(*coordinates)

    def test_invalid_codes(self):
        for code in ("BNKY7", "AQR94-2KF0", "AQR94-VNF7-extra"):
            with self.subTest(code=code), self.assertRaises(ValueError):
                zag4.decode(code)


if __name__ == "__main__":
    unittest.main()

