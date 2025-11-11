# 🧠 TP4 : Polymorphisme – Programmation Orientée Objet en Python

## 🎯 Objectif général
Mettre en pratique **l’héritage**, **les classes abstraites** et le **polymorphisme** en Python.  
Ce TP illustre comment des objets de différentes classes peuvent partager une **interface commune** et être manipulés **de manière interchangeable**.

---

## 📚 Contenu du TP

### ⚙️ Exercice 1 – Les animaux parlants
**Objectif :** montrer le polymorphisme simple par redéfinition de méthode.  
Chaque classe dérivée d’`Animal` implémente la méthode `parler()`.

## Résultat visuel

<div align="center"> <img src="image/Exercice1.jpg" alt="Résultat Exercice 1" width="1000"/> <p><em>Figure 1</em></p> </div>

⚙️ Exercice 2 – Formes géométriques

Objectif : utiliser des classes abstraites et des méthodes redéfinies pour calculer des aires.

Principe :

Classe abstraite Forme(ABC) avec méthode aire().

Sous-classes : Cercle, Rectangle, Triangle, Carré.


## Résultat visuel
<div align="center"> <img src="image/Exercice2.jpg" alt="Résultat Exercice 2" width="1000"/> <p><em>Figure 2</em></p> </div>

⚙️ Exercice 3 – Système de paiements

Objectif : appliquer le polymorphisme et la substitution dynamique
pour différents moyens de paiement (CarteBancaire, PayPal, Crypto).

Principe :

Classe abstraite Paiement avec méthode payer().

Sous-classes :

CarteBancaire → numéro + cvv

PayPal → email + token

Crypto → wallet_id + réseau (BTC, ETH…)

## Résultat visuel

<div align="center"> <img src="image/Exercice3.jpg" alt="Résultat Exercice 3" width="1000"/> <p><em>Figure 3</em></p> </div>
 
## 🧩 Concepts abordés

Héritage : factorisation de code commun.

Classes abstraites (ABC, @abstractmethod).

Polymorphisme : un même appel (payer(), aire(), parler()) agit selon le type réel de l’objet.

Substitution : les sous-classes peuvent remplacer la superclasse.

Encapsulation : usage d’attributs protégés (_montant).

### 🗂️ Organisation conseillée du dossier
````bash
TP4/
│
├── Exercice1/
│   ├── animaux.py
│   
│
├── Exercice2/
│   ├── formes.py
│  
│
├── Exercice3/
│   ├── paiements.py
│   └── test_paiements.py
├──image
└── README.md

````
