# 🍽️ Mini-Restaurant System

Ce projet est une application de gestion de restaurant permettant de piloter le menu, les prises de commandes par table et de générer des résumés d'activité. 

Initialement conçu comme un moteur logique en **Python**, le projet évolue vers une architecture moderne avec une interface utilisateur développée sous **Angular**.

## 🚀 Fonctionnalités actuelles (Backend Python)

* **Gestion du Menu :** Ajout dynamique de plats avec gestion des prix.
* **Système de Commandes :** Prise de commandes multi-plats assignées à des tables spécifiques.
* **Résumé d'Activité :** Affichage clair des ventes, du chiffre d'affaires et de l'état des tables.

## 🛠️ Stack Technique

* **Logic (Backend) :** Python 3.x
* **Interface (Frontend) :** Angular 17+ (en cours d'intégration)

## 📖 Exemple d'utilisation du script

```python
from restaurant import Restaurant

# Création de l'établissement
resto = Restaurant("Le Délice")

# Configuration du menu
resto.menu.ajouter_plat("Pizza", 12)
resto.menu.ajouter_plat("Ndole poulet", 45)

# Prise de commande pour la table n°2
resto.commande.prendre_commandes([("Pizza", 4), ("Ndole poulet", 8)], table=2)

# Affichage du bilan
resto.afficher_resume()
