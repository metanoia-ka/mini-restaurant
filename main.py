from restaurant import Restaurant

# 🔍 Exemple d'utilisation :
if __name__ == "__main__":
    resto = Restaurant("Le Délice")

    resto.menu.ajouter_plat("Pizza", 12)
    resto.menu.ajouter_plat("Salade", 8)
    resto.menu.ajouter_plat("Tiramisu", 6)
    resto.menu.ajouter_plat("Ndole poulet", 45)
    #resto.menu.ajouter_plat("Pizza", 30)

    resto.commande.prendre_commandes([("Pizza", 4), ("Salade", 2)], table=1)
    resto.commande.prendre_commandes([("Pizza", 4), ("Tiramisu", 2), ("Ndole poulet", 8)], table=2)
    resto.commande.prendre_commandes([("Salade", 4), ("Pizza", 4), ("Tiramisu", 6)], table=3)

    resto.afficher_resume()