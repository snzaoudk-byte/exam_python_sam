# 🎮 Jeu du Pendu – Python (Pygame)

## 📌 Description

Ce projet est une implémentation graphique du **Jeu du Pendu** développée en **Python** avec la bibliothèque **Pygame**.
Le joueur doit deviner un mot lettre par lettre avant d’atteindre le nombre maximum d’erreurs autorisées.

Le jeu repose sur une **boucle de jeu Pygame**, une gestion du clavier et un affichage graphique dynamique.

---

## 🛠️ Technologies utilisées

* **Python 3**
* **Pygame**
* **random**

---

## 📦 Installation

### 1️⃣ Installer Python

Télécharger Python depuis le site officiel :
👉 [https://www.python.org/downloads/](https://www.python.org/downloads/)

### 2️⃣ Installer Pygame

Dans un terminal ou une invite de commande :

```bash
pip install pygame
```

---

## ▶️ Lancer le jeu

```bash
python pendu_pygame.py
```

---

## 🎯 Fonctionnalités

* 🎲 Mot choisi aléatoirement
* ⌨️ Entrée des lettres via le clavier
* ❌ Maximum de **7 erreurs**
* 🖍️ Dessin progressif du pendu (graphique)
* 🏆 Système de score :

  * +10 points si le mot est trouvé
  * -5 points en cas de défaite
* 🔁 Nouvelle partie automatique
* 📜 Affichage des lettres déjà essayées

---

## 🧠 Règles du jeu

1. Un mot est sélectionné aléatoirement
2. Le joueur appuie sur une lettre du clavier
3. Chaque mauvaise lettre ajoute une partie du pendu
4. Après **7 erreurs**, la partie est perdue
5. Une nouvelle partie commence automatiquement

---

## 🧩 Structure du projet

```
📁 jeu-du-pendu/
│
├── pendu_pygame.py   # Code principal du jeu
└── README.md         # Documentation
```

---

## 🎮 Commandes du jeu

| Action         | Description         |
| -------------- | ------------------- |
| Touche lettre  | Proposer une lettre |
| Fermer fenêtre | Quitter le jeu      |

---

## 🧠 Concepts abordés

* Programmation orientée objet (POO)
* Boucle de jeu avec Pygame
* Gestion des événements clavier
* Logique conditionnelle
* Affichage graphique 2D

---

## 🚀 Améliorations possibles

* Ajout d’images PNG pour le pendu
* Ajout de sons (victoire / défaite)
* Menu principal
* Niveaux de difficulté
* Sauvegarde du score
* Catégories de mots

---

## 👨‍💻 Auteur

Projet réalisé par NZAOU Samarange Edna en **Python / Pygame** dans un cadre pédagogique
📚 **L2 Cybersécurité / Programmation**

