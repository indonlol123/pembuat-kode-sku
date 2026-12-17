import unittest
from main import buat_sku
class T(unittest.TestCase):
    def test_sku(self): self.assertEqual(buat_sku("Minuman","Kopi Susu Gula",7),"MIN-KSG-0007")
if __name__=="__main__": unittest.main()
