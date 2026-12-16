import unittest
from hesap import indirimli_fiyat

class TestHesap(unittest.TestCase):
    def test_yuzde_25_indirim(self):
        self.assertEqual(indirimli_fiyat(200, 25), 150)
