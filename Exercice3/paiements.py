from abc import ABC, abstractmethod

def _valider_montant(montant: float):
    if not isinstance(montant, (int, float)) or montant <= 0:
        raise ValueError("Montant invalide (doit être > 0).")

def _luhn_ok(numero: str) -> bool:
    digits = [int(c) for c in numero if c.isdigit()]
    if len(digits) < 12:
        return False
    s = 0
    rev = digits[::-1]
    for i, d in enumerate(rev):
        if i % 2 == 1:
            d *= 2
            if d > 9: d -= 9
        s += d
    return s % 10 == 0

class Paiement(ABC):
    def __init__(self, montant: float):
        _valider_montant(montant)
        self._montant = float(montant)

    @abstractmethod
    def payer(self) -> str:
        pass

class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not _luhn_ok(numero): raise ValueError("Numéro de carte invalide.")
        if not (cvv.isdigit() and len(cvv) in (3, 4)): raise ValueError("CVV invalide.")
        self.numero = numero
        self.cvv = cvv

    def payer(self) -> str:
        masque = "*" * (len(self.numero) - 4) + self.numero[-4:]
        return f"Paiement CARTE accepté : {self._montant:.2f} € via {masque}"

class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email: raise ValueError("Email PayPal invalide.")
        if not token.strip(): raise ValueError("Token PayPal invalide.")
        self.email = email
        self.token = token

    def payer(self) -> str:
        return f"Paiement PAYPAL accepté : {self._montant:.2f} € pour {self.email}"

class Crypto(Paiement):
    RESEAUX = {"BTC", "ETH", "MATIC", "SOL", "BNB"}

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if not wallet_id.strip(): raise ValueError("Wallet ID invalide.")
        reseau = reseau.upper()
        if reseau not in self.RESEAUX: raise ValueError(f"Réseau non supporté: {reseau}")
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self) -> str:
        short = (self.wallet_id[:6] + "...") if len(self.wallet_id) > 9 else self.wallet_id
        return f"Paiement CRYPTO accepté : {self._montant:.2f} € sur {self.reseau} ({short})"

def traiter_paiements(liste):
    for p in liste:
        print(p.payer())

if __name__ == "__main__":
    cb1 = CarteBancaire(59.9, "4539 1488 0343 6467", "123")
    cb2 = CarteBancaire(120,  "4012 8888 8888 1881", "987")  

    pp1 = PayPal(15.5, "alice@example.com", "tok_1")
    pp2 = PayPal(299.99, "bob@shop.org", "tok_2")

    cr1 = Crypto(75, "0xABCDEF1234567890", "ETH")
    cr2 = Crypto(12.34, "bc1qxy2kgdygjr", "BTC")

    traiter_paiements([cb1, cb2, pp1, pp2, cr1, cr2])

