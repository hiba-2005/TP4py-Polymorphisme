import unittest
from paiements import CarteBancaire, PayPal, Crypto

class TestPaiements(unittest.TestCase):
    def test_carte(self):
        p = CarteBancaire(10, "4539 1488 0343 6467", "123")
        self.assertIn("Paiement CARTE accepté", p.payer())
        self.assertIn("10.00 €", p.payer())

    def test_paypal(self):
        p = PayPal(20.5, "u@ex.com", "t")
        self.assertIn("Paiement PAYPAL accepté", p.payer())
        self.assertIn("20.50 €", p.payer())

    def test_crypto(self):
        p = Crypto(7.99, "0xWALLET", "ETH")
        self.assertIn("Paiement CRYPTO accepté", p.payer())
        self.assertIn("7.99 €", p.payer())

    def test_montant_invalide(self):
        with self.assertRaises(ValueError):
            PayPal(0, "a@b.c", "x")

    def test_luhn_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(5, "1234 5678 9012", "123")

    def test_reseau_invalide(self):
        with self.assertRaises(ValueError):
            Crypto(1, "id", "DOGE")

if __name__ == "__main__":
    unittest.main()
