from menu import Menu
from commande import Commande
from facture import Facture


class Restaurant:
    def __init__(self, nom):
        self.nom = nom
        self.menu = Menu()
        self.commande = Commande()
        self.facture = Facture(self.menu, self.commande)

    def afficher_resume(self):
        print(f"\n--- Résumé du restaurant « {self.nom} » ---")
        self.menu.afficher_menu()
        print("\nCommandes :")
        self.commande.afficher_commandes()
        print("\nFactures :")
        for table in self.commande.commandes:
            self.facture.generer_facture(table)
        print("\n-------------------------------------------")