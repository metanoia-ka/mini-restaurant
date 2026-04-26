from collections import OrderedDict


class Commande:
    def __init__(self):
        self.commandes = OrderedDict()

    def prendre_commandes(self, commande, table):
        """Ajoute ou met à jour une commande pour une table"""
        # commande est une liste de tuples : (plat, quantité)
        self.commandes[table] = commande

    def afficher_commandes(self):
        #print(self.commandes.items())
        for table, commande in self.commandes.items():
            details = ", ".join(f"{plat} (x{price})" for plat, price in commande)
            print(f"Table {table} → {details}.")

    def get_commande(self, table):
        return self.commandes.get(table, [])